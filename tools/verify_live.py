#!/usr/bin/env python3
"""Verify that the deployed discovery surfaces match the audited release."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BASE = "https://bigbudman.com/"
USER_AGENT = "BigBudMan-Live-Release-Audit/1.0"
CANONICAL_RE = re.compile(
    r'<link\b(?=[^>]*\brel=["\']canonical["\'])(?=[^>]*\bhref=["\']([^"\']+)["\'])[^>]*>',
    re.IGNORECASE,
)


def release_pages(manifest: dict, sitemap_dates: dict[str, str]) -> dict[str, tuple[str, Path, str]]:
    """Require every declared new/updated URL to be covered, and resolve safe local HTML paths."""
    freshness = manifest["freshness_surfaces"]
    articles = [row["url"] for key in ("pages", "improved_pages") for row in manifest.get(key, [])]
    if any(url not in freshness for url in articles):
        raise RuntimeError("publication manifest: a new or improved page is missing from the live release check")
    expected_origin = urlsplit(DEFAULT_BASE)
    paths = {}
    for url, date in (manifest.get("supporting_surfaces", {}) | freshness).items():
        parsed = urlsplit(url)
        if ((parsed.scheme, parsed.netloc) != (expected_origin.scheme, expected_origin.netloc)
                or parsed.query or parsed.fragment or not parsed.path.endswith("/")
                or not re.fullmatch(r"/(?:[a-z0-9-]+/)*", parsed.path)):
            raise RuntimeError(f"{url}: expected a canonical directory URL")
        if sitemap_dates.get(url) != date:
            raise RuntimeError(f"{url}: manifest freshness date {date} does not match the live sitemap")
        paths[url] = (parsed.path, ROOT / parsed.path.lstrip("/") / "index.html", date)
    return paths


def verify_page_body(body: bytes, local_file: Path, url: str) -> str:
    if not local_file.is_file():
        raise RuntimeError(f"{url}: audited HTML file is missing in the checked-in release")
    if body != local_file.read_bytes():
        raise RuntimeError(f"{url}: live HTML differs from the audited release")
    return body.decode("utf-8")


def request(url: str, timeout: int) -> tuple[bytes, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/xml,text/html,application/json,text/plain;q=0.8,*/*;q=0.5",
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"{url}: expected HTTP 200, received {response.status}")
        return response.read(), response.headers.get("Content-Type", "")


def sitemap_records(payload: bytes, label: str) -> list[tuple[str, str]]:
    try:
        root = ET.fromstring(payload)
    except ET.ParseError as exc:
        raise RuntimeError(f"{label}: invalid XML: {exc}") from exc
    namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    records = []
    for node in root.findall("sm:url", namespace):
        loc = node.findtext("sm:loc", default="", namespaces=namespace).strip()
        lastmod = node.findtext("sm:lastmod", default="", namespaces=namespace).strip()
        if not loc or not lastmod:
            raise RuntimeError(f"{label}: every URL needs loc and lastmod")
        records.append((loc, lastmod))
    if not records:
        raise RuntimeError(f"{label}: no canonical URL records found")
    return records


def verify_once(base_url: str, timeout: int) -> str:
    expected_manifest = json.loads((ROOT / "publication-manifest.json").read_text(encoding="utf-8"))
    live_manifest_bytes, manifest_type = request(urljoin(base_url, "publication-manifest.json"), timeout)
    if "json" not in manifest_type.lower():
        raise RuntimeError(f"publication manifest: expected JSON content type, received {manifest_type!r}")
    try:
        live_manifest = json.loads(live_manifest_bytes)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"publication manifest: invalid live JSON: {exc}") from exc
    if live_manifest != expected_manifest:
        raise RuntimeError("publication manifest: live payload does not match the checked-in release")

    expected_sitemap = (ROOT / "sitemap.xml").read_bytes()
    live_sitemap, sitemap_type = request(urljoin(base_url, "sitemap.xml"), timeout)
    if "xml" not in sitemap_type.lower():
        raise RuntimeError(f"canonical sitemap: expected XML content type, received {sitemap_type!r}")
    expected_records = sitemap_records(expected_sitemap, "checked-in sitemap")
    live_records = sitemap_records(live_sitemap, "live canonical sitemap")
    if live_records != expected_records:
        raise RuntimeError("canonical sitemap: live URL/lastmod records do not match the checked-in release")

    expected_sitemap_index = (ROOT / "sitemap-index.xml").read_bytes()
    live_sitemap_index, sitemap_index_type = request(urljoin(base_url, "sitemap-index.xml"), timeout)
    if "xml" not in sitemap_index_type.lower():
        raise RuntimeError(f"sitemap index: expected XML content type, received {sitemap_index_type!r}")
    if live_sitemap_index != expected_sitemap_index:
        raise RuntimeError("sitemap index: live payload does not match the checked-in release")
    try:
        sitemap_index_root = ET.fromstring(live_sitemap_index)
    except ET.ParseError as exc:
        raise RuntimeError(f"sitemap index: invalid XML: {exc}") from exc
    sitemap_namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_index_nodes = sitemap_index_root.findall("sm:sitemap", sitemap_namespace)
    section_names = ("core", "guides", "gear", "legal", "strains")
    expected_section_urls = [urljoin(DEFAULT_BASE, f"sitemap-{name}.xml") for name in section_names]
    live_section_urls = [node.findtext("sm:loc", default="", namespaces=sitemap_namespace) for node in sitemap_index_nodes]
    if live_section_urls != expected_section_urls:
        raise RuntimeError("sitemap index: section sitemap order or location is inconsistent")
    if any(node.find("sm:lastmod", sitemap_namespace) is not None for node in sitemap_index_nodes):
        raise RuntimeError("sitemap index: untracked sitemap-file lastmod was published")
    if b'<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>' not in live_sitemap_index:
        raise RuntimeError("sitemap index: stylesheet reference is missing")
    section_records = []
    for name in section_names:
        filename = f"sitemap-{name}.xml"
        expected_section = (ROOT / filename).read_bytes()
        live_section, section_type = request(urljoin(base_url, filename), timeout)
        if "xml" not in section_type.lower():
            raise RuntimeError(f"{filename}: expected XML content type, received {section_type!r}")
        if live_section != expected_section:
            raise RuntimeError(f"{filename}: live payload does not match the checked-in release")
        section_records.extend(sitemap_records(live_section, f"live {filename}"))
    if len(section_records) != len(set(section_records)) or set(section_records) != set(live_records):
        raise RuntimeError("section sitemaps: records must be non-overlapping and match the aggregate sitemap")

    expected_xsl = (ROOT / "sitemap.xsl").read_bytes()
    live_xsl, xsl_type = request(urljoin(base_url, "sitemap.xsl"), timeout)
    if not any(token in xsl_type.lower() for token in ("xml", "text/")):
        raise RuntimeError(f"sitemap stylesheet: expected XML or text content type, received {xsl_type!r}")
    if live_xsl != expected_xsl:
        raise RuntimeError("sitemap stylesheet: live payload does not match the checked-in release")

    expected_discovery = json.loads((ROOT / "discovery-status.json").read_text(encoding="utf-8"))
    live_discovery_bytes, discovery_type = request(urljoin(base_url, "discovery-status.json"), timeout)
    if "json" not in discovery_type.lower():
        raise RuntimeError(f"discovery status: expected JSON content type, received {discovery_type!r}")
    live_discovery = json.loads(live_discovery_bytes)
    if live_discovery != expected_discovery:
        raise RuntimeError("discovery status: live payload does not match the checked-in release")
    if (
        live_discovery.get("canonical_url_count") != len(live_records)
        or live_discovery.get("sitemap_sha256") != hashlib.sha256(live_sitemap).hexdigest()
        or live_discovery.get("sitemap_index_sha256") != hashlib.sha256(live_sitemap_index).hexdigest()
        or live_discovery.get("canonical_sitemap") != urljoin(DEFAULT_BASE, "sitemap.xml")
        or live_discovery.get("sitemap_index") != urljoin(DEFAULT_BASE, "sitemap-index.xml")
        or live_discovery.get("legacy_payload_matches_canonical") is not True
    ):
        raise RuntimeError("discovery status: URL count, canonical sitemap, or SHA-256 evidence is inconsistent")

    legacy_url = urljoin(base_url, "index.php?xml_sitemap=params=")
    live_legacy_sitemap, _legacy_type = request(legacy_url, timeout)
    live_legacy_records = sitemap_records(live_legacy_sitemap, "live legacy sitemap endpoint")
    if live_legacy_records != live_records:
        raise RuntimeError("legacy sitemap endpoint: live URL/lastmod records do not match the live canonical sitemap")

    expected_inventory = json.loads((ROOT / "content-inventory.json").read_text(encoding="utf-8"))
    live_inventory_bytes, inventory_type = request(urljoin(base_url, "content-inventory.json"), timeout)
    if "json" not in inventory_type.lower():
        raise RuntimeError(f"content inventory: expected JSON content type, received {inventory_type!r}")
    try:
        live_inventory = json.loads(live_inventory_bytes)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"content inventory: invalid live JSON: {exc}") from exc
    if live_inventory != expected_inventory:
        raise RuntimeError("content inventory: live payload does not match the checked-in release")
    inventory_urls = [record["url"] for record in live_inventory["pages"]]
    sitemap_urls = [url for url, _ in live_records]
    if (
        live_inventory.get("page_count") != len(live_records)
        or len(inventory_urls) != len(set(inventory_urls))
        or set(inventory_urls) != set(sitemap_urls)
    ):
        raise RuntimeError("content inventory: live page count or canonical URL set differs from the sitemap")

    robots_bytes, robots_type = request(urljoin(base_url, "robots.txt"), timeout)
    if not any(token in robots_type.lower() for token in ("text/plain", "text/")):
        raise RuntimeError(f"robots.txt: expected text content type, received {robots_type!r}")
    robots = robots_bytes.decode("utf-8")
    canonical_sitemap = f"Sitemap: {urljoin(DEFAULT_BASE, 'sitemap.xml')}"
    sitemap_index = f"Sitemap: {urljoin(DEFAULT_BASE, 'sitemap-index.xml')}"
    if robots.count(canonical_sitemap) != 1 or robots.count(sitemap_index) != 1:
        raise RuntimeError("robots.txt: canonical sitemap or sitemap-index declaration is missing or duplicated")

    checked = 0
    canonical_bundles: set[str] = set()
    for url, (path, local_file, expected_date) in release_pages(expected_manifest, dict(live_records)).items():
        path_url = urljoin(base_url, path.lstrip("/"))
        body, content_type = request(path_url, timeout)
        if "html" not in content_type.lower():
            raise RuntimeError(f"{url}: expected HTML content type, received {content_type!r}")
        html = verify_page_body(body, local_file, url)
        canonical_match = CANONICAL_RE.search(html)
        expected_canonical = urljoin(DEFAULT_BASE, path.lstrip("/"))
        if not canonical_match or canonical_match.group(1) != expected_canonical:
            actual = canonical_match.group(1) if canonical_match else "missing"
            raise RuntimeError(f"{url}: canonical mismatch ({actual!r})")
        if '<script data-https-upgrade>if(location.protocol==="http:")' not in html:
            raise RuntimeError(f"{url}: same-host HTTP-to-HTTPS browser fallback is missing")
        if expected_date not in html:
            raise RuntimeError(f"{url}: freshness date {expected_date} is not visible in the live HTML")
        canonical_bundles.update(
            urljoin(path_url, src)
            for src in re.findall(r'<script[^>]+src="([^"]*assets/js/app(?:-[0-9]+)?\.js)"', html)
        )
        checked += 1

    if not canonical_bundles:
        raise RuntimeError("No live application bundle was discovered on freshness surfaces")
    for bundle_url in sorted(canonical_bundles):
        bundle_bytes, bundle_type = request(bundle_url, timeout)
        if "javascript" not in bundle_type.lower():
            raise RuntimeError(f"{bundle_url}: expected JavaScript content type, received {bundle_type!r}")
        bundle = bundle_bytes.decode("utf-8")
        for marker in (
            "const canonicalHost = 'bigbudman.com'",
            "location.protocol !== 'https:'",
            "location.hostname !== canonicalHost",
            "location.pathname + location.search + location.hash",
        ):
            if marker not in bundle:
                raise RuntimeError(f"{bundle_url}: canonical-host fallback marker {marker!r} is missing")

    return f"manifest, robots, content inventory, discovery-status evidence, five section sitemaps plus the aggregate and stylesheet, {len(live_records)} canonical sitemap URLs, live legacy sitemap parity, canonical-host fallbacks, and exact HTML/sitemap freshness for {checked} release pages"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=DEFAULT_BASE)
    parser.add_argument("--attempts", type=int, default=12)
    parser.add_argument("--interval", type=int, default=15)
    parser.add_argument("--timeout", type=int, default=20)
    args = parser.parse_args()
    if args.attempts < 1 or args.interval < 0 or args.timeout < 1:
        parser.error("attempts and timeout must be positive; interval cannot be negative")

    base_url = args.base_url.rstrip("/") + "/"
    last_error: Exception | None = None
    for attempt in range(1, args.attempts + 1):
        try:
            summary = verify_once(base_url, args.timeout)
        except (RuntimeError, UnicodeDecodeError, urllib.error.URLError) as exc:
            last_error = exc
            print(f"LIVE DISCOVERY AUDIT: attempt {attempt}/{args.attempts} pending — {exc}", flush=True)
            if attempt < args.attempts:
                time.sleep(args.interval)
            continue
        print(f"LIVE DISCOVERY AUDIT: PASS — {summary}")
        return 0
    print(f"LIVE DISCOVERY AUDIT: FAIL — {last_error}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
