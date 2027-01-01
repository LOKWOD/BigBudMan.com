#!/usr/bin/env python3
"""Dependency-free quality audit for the generated Big Bud Man publication."""
from __future__ import annotations
from html.parser import HTMLParser
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit
from datetime import datetime, timedelta
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "_site").resolve()
REPOSITORY = Path(__file__).resolve().parents[1]


class Inspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.h1 = 0
        self.headings: list[int] = []
        self.description = ""
        self.canonical = ""
        self.links: list[str] = []
        self.anchors: list[str] = []
        self.anchor_attrs: list[dict[str, str | None]] = []
        self.ids: list[str] = []
        self.images: list[tuple[str, str | None]] = []
        self.image_attrs: list[dict[str, str | None]] = []
        self.forms: list[str] = []
        self.meta: list[dict[str, str | None]] = []
        self.jsonld: list[str] = []
        self._jsonld_buffer: list[str] | None = None
    def handle_starttag(self, tag: str, attrs) -> None:
        a = dict(attrs)
        if tag == "title": self._in_title = True
        elif tag == "h1": self.h1 += 1
        if re.fullmatch(r"h[1-6]", tag): self.headings.append(int(tag[1]))
        elif tag == "meta" and a.get("name") == "description": self.description = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical": self.canonical = a.get("href", "")
        if tag == "meta": self.meta.append(a)
        if tag == "script" and a.get("type") == "application/ld+json": self._jsonld_buffer = []
        if tag in {"a", "link"} and a.get("href"): self.links.append(a["href"])
        elif tag in {"script", "img", "source"} and a.get("src"): self.links.append(a["src"])
        if tag == "img":
            self.images.append((a.get("src", ""), a.get("alt")))
            self.image_attrs.append(a)
        if tag == "form": self.forms.append(a.get("action", ""))
        if tag == "a" and a.get("href"):
            self.anchors.append(a["href"])
            self.anchor_attrs.append(a)
        if a.get("id"): self.ids.append(a["id"])
    def handle_endtag(self, tag: str) -> None:
        if tag == "title": self._in_title = False
        if tag == "script" and self._jsonld_buffer is not None:
            self.jsonld.append("".join(self._jsonld_buffer))
            self._jsonld_buffer = None
    def handle_data(self, data: str) -> None:
        if self._in_title: self.title += data
        if self._jsonld_buffer is not None: self._jsonld_buffer.append(data)


def resolve_local(page: Path, target: str) -> Path | None:
    parts = urlsplit(target)
    if parts.scheme or target.startswith(("//", "mailto:", "tel:", "javascript:", "#", "data:")):
        return None
    clean = parts.path
    if not clean: return None
    resolved = ROOT / clean.lstrip("/") if clean.startswith("/") else (page.parent / clean).resolve()
    if clean.endswith("/") or resolved.is_dir(): resolved = resolved / "index.html"
    return resolved


def audit_404_root_paths(failures: list[str]) -> None:
    page = ROOT / "404.html"
    if not page.is_file():
        failures.append("Publication is missing the custom 404 page")
        return
    parser = Inspector()
    parser.feed(page.read_text(encoding="utf-8"))
    for target in parser.links:
        parts = urlsplit(target)
        if parts.scheme or target.startswith(("//", "mailto:", "tel:", "javascript:", "#", "data:")):
            continue
        if not parts.path:
            continue
        if not parts.path.startswith("/"):
            failures.append(f"404.html: local route depends on the missing URL depth: {target}")
            continue
        destination = resolve_local(page, target)
        if destination is not None and not destination.is_file():
            failures.append(f"404.html: root-relative recovery route is missing: {target}")


def main() -> int:
    failures: list[str] = []
    for workflow_name in ("pages.yml", "audit.yml"):
        workflow_path = REPOSITORY / ".github" / "workflows" / workflow_name
        try:
            workflow = workflow_path.read_text(encoding="utf-8")
            preflight = "Validate checked-in Python entry points"
            command = "python -m py_compile tools/build_site.py tools/audit_site.py"
            restore = "Verify and restore publication source"
            if preflight not in workflow or command not in workflow:
                failures.append(f"{workflow_name}: missing checked-in Python entry-point preflight")
            elif workflow.index(preflight) > workflow.index(restore):
                failures.append(f"{workflow_name}: source preflight must run before archive restoration")
        except Exception as exc:
            failures.append(f"{workflow_name}: cannot verify workflow source preflight: {exc}")
    # The repository intentionally keeps the deployable publication at root as
    # a human-browseable witness of the same tree uploaded by GitHub Pages.
    # Reject drift instead of allowing checked-in pages to lag the audited
    # generated artifact.
    if ROOT == REPOSITORY / "_site":
        missing_from_root: list[str] = []
        different_from_root: list[str] = []
        for generated in sorted(path for path in ROOT.rglob("*") if path.is_file()):
            relative = generated.relative_to(ROOT)
            checked_in = REPOSITORY / relative
            if not checked_in.is_file():
                missing_from_root.append(relative.as_posix())
            elif checked_in.read_bytes() != generated.read_bytes():
                different_from_root.append(relative.as_posix())
        if missing_from_root:
            failures.append(
                "Checked-in publication is missing generated files: "
                + ", ".join(missing_from_root[:12])
            )
        if different_from_root:
            failures.append(
                "Checked-in publication differs from audited build: "
                + ", ".join(different_from_root[:12])
            )
    html_files = sorted(ROOT.rglob("*.html"))
    if len(html_files) < 270: failures.append(f"Publication regressed below the 270-page baseline; found {len(html_files)}")
    audit_404_root_paths(failures)
    try:
        batch = json.loads((ROOT / "publication-manifest.json").read_text())
        batch_date = datetime.strptime(batch.get("publication_date", ""), "%Y-%m-%d")
        batch_paths = {}
        for item in batch.get("pages", []):
            url = urlsplit(item.get("url", ""))
            if url.scheme != "https" or url.netloc != "bigbudman.com":
                failures.append(f"Publication manifest has an off-domain or non-HTTPS URL: {item.get('url')}")
                continue
            route = url.path.lstrip("/")
            batch_paths[(route + "index.html") if route.endswith("/") else route] = item
    except Exception as exc:
        batch = {}
        batch_date = None
        batch_paths = {}
        failures.append(f"Invalid publication manifest before page audit: {exc}")
    titles: dict[str, Path] = {}
    descriptions: dict[str, Path] = {}
    canonicals: dict[str, Path] = {}
    expected_sitemap: set[str] = set()
    expected_sitemap_dates: dict[str, str] = {}
    expected_search: set[str] = set()
    incoming: dict[str, int] = {}
    incoming_sources: dict[str, set[str]] = {}
    fragment_cache: dict[Path, set[str]] = {}
    honeypot_count = 0
    collection_card_routes: dict[str, Path] = {}

    def document_ids(path: Path) -> set[str]:
        if path not in fragment_cache:
            target_parser = Inspector()
            target_parser.feed(path.read_text(encoding="utf-8"))
            fragment_cache[path] = set(target_parser.ids)
        return fragment_cache[path]

    for page in html_files:
        text = page.read_text(encoding="utf-8")
        parser = Inspector(); parser.feed(text)
        rel = page.relative_to(ROOT)
        for card_match in re.finditer(r'<a\s+class="library-card"(?P<attrs>[^>]*)>', text, re.I):
            attrs = card_match.group("attrs")
            href_match = re.search(r'\bhref="([^"]+)"', attrs)
            date_match = re.search(r'\bdata-updated="([^"]+)"', attrs)
            if not href_match or not date_match:
                failures.append(f"{rel}: collection card is missing href or data-updated")
                continue
            href = href_match.group(1)
            if href in collection_card_routes:
                failures.append(f"{rel}: duplicate collection card route {href}")
                continue
            collection_card_routes[href] = page
            try:
                datetime.strptime(date_match.group(1), "%Y-%m-%d")
            except ValueError:
                failures.append(f"{rel}: collection card has malformed review date for {href}")
                continue
            destination = resolve_local(page, href)
            if destination is None or not destination.is_file():
                failures.append(f"{rel}: collection card destination is missing for {href}")
                continue
            destination_parser = Inspector()
            destination_parser.feed(destination.read_text(encoding="utf-8"))
            destination_modified = ""
            for raw_schema in destination_parser.jsonld:
                try:
                    schema = json.loads(raw_schema)
                except Exception:
                    continue
                nodes = schema.get("@graph", []) if isinstance(schema, dict) else []
                article = next((node for node in nodes if node.get("@type") == "Article"), None)
                if article:
                    destination_modified = article.get("dateModified", "")
                    break
            if date_match.group(1) != destination_modified:
                failures.append(
                    f"{rel}: collection card date {date_match.group(1)} does not match "
                    f"{href} article dateModified {destination_modified or 'missing'}"
                )
        if '<html lang="en-US">' not in text: failures.append(f"{rel}: missing en-US language")
        if '<script data-https-upgrade>if(location.protocol==="http:")' not in text:
            failures.append(f"{rel}: missing same-host HTTP-to-HTTPS browser fallback")
        if parser.h1 != 1: failures.append(f"{rel}: expected one h1, found {parser.h1}")
        if parser.headings and parser.headings[0] != 1:
            failures.append(f"{rel}: heading outline starts with h{parser.headings[0]} instead of h1")
        for previous, current in zip(parser.headings, parser.headings[1:]):
            if current > previous + 1:
                failures.append(f"{rel}: heading outline jumps from h{previous} to h{current}")
                break
        duplicate_ids = [value for value, count in Counter(parser.ids).items() if count > 1]
        if duplicate_ids: failures.append(f"{rel}: duplicate HTML id values: {', '.join(sorted(duplicate_ids))}")
        search_dialog_tag = re.search(r'<dialog\b[^>]*\bdata-search-dialog\b[^>]*>', text, re.I)
        if not search_dialog_tag:
            failures.append(f"{rel}: missing site-search dialog")
        else:
            dialog_tag = search_dialog_tag.group(0)
            labelled = re.search(r'\baria-labelledby="([^"]+)"', dialog_tag)
            described = re.search(r'\baria-describedby="([^"]+)"', dialog_tag)
            if not labelled or labelled.group(1) not in parser.ids:
                failures.append(f"{rel}: site-search dialog has no valid accessible name target")
            if not described or described.group(1) not in parser.ids:
                failures.append(f"{rel}: site-search dialog has no valid instruction target")
        for section_number, related in enumerate(re.findall(r'<section class="related-section".*?</section>', text, re.S), start=1):
            destinations = re.findall(r'<a href="([^"]+)"', related)
            duplicates = sorted(target for target, count in Counter(destinations).items() if count > 1)
            if duplicates:
                failures.append(f"{rel}: related section {section_number} repeats destinations: {', '.join(duplicates)}")
        if not parser.title.strip(): failures.append(f"{rel}: missing title")
        if len(parser.title.strip()) > 60: failures.append(f"{rel}: title longer than 60 characters")
        if len(parser.description.strip()) < 60: failures.append(f"{rel}: description shorter than 60 characters")
        if len(parser.description.strip()) > 160: failures.append(f"{rel}: description longer than 160 characters")
        if not parser.canonical.startswith("https://bigbudman.com/"): failures.append(f"{rel}: invalid canonical")
        for value, collection, label in ((parser.title.strip(),titles,"title"),(parser.description.strip(),descriptions,"description"),(parser.canonical,canonicals,"canonical")):
            if value in collection: failures.append(f"{rel}: duplicate {label} also in {collection[value].relative_to(ROOT)}")
            collection[value] = page
        if rel.as_posix() not in {"404.html","thank-you/index.html"}:
            expected_sitemap.add(parser.canonical)
            rel_url = rel.as_posix()
            expected_search.add("/" if rel_url == "index.html" else f"/{rel_url[:-10]}" if rel_url.endswith("/index.html") else f"/{rel_url}")
        if re.search(r"\b(?:lorem ipsum|TODO|FIXME|coming soon)\b|\{name\}", text, re.I): failures.append(f"{rel}: placeholder text")
        for table_match in re.finditer(r"<table\b[^>]*>", text, re.I):
            table_tag = table_match.group(0)
            if 'aria-labelledby="' not in table_tag:
                failures.append(f"{rel}: data table is not section-labelled")
                continue
            if 'tabindex="0"' in table_tag:
                continue
            before = text[:table_match.start()]
            region_start = before.rfind('<div class="comparison-table"')
            if region_start <= before.rfind('</div>'):
                failures.append(f"{rel}: data table is not keyboard-focusable")
                continue
            region_end = text.find('>', region_start)
            region_tag = text[region_start:region_end + 1]
            if not all(marker in region_tag for marker in ('tabindex="0"', 'role="region"', 'aria-labelledby="')):
                failures.append(f"{rel}: data table scroll region is not keyboard-focusable and section-labelled")
        for table_number, table_html in enumerate(re.findall(r'<table\b[^>]*>.*?</table>', text, re.I | re.S), start=1):
            headers = re.findall(r'<th\b[^>]*>', table_html, re.I)
            for header in headers:
                if not re.search(r'\bscope="(?:col|row)"', header, re.I):
                    failures.append(f"{rel}: table {table_number} has an unscoped header")
            for thead in re.findall(r'<thead\b[^>]*>.*?</thead>', table_html, re.I | re.S):
                if re.search(r'<th\b(?![^>]*\bscope="col")[^>]*>', thead, re.I):
                    failures.append(f"{rel}: table {table_number} has a column header without scope=col")
            for tbody in re.findall(r'<tbody\b[^>]*>.*?</tbody>', table_html, re.I | re.S):
                if re.search(r'<th\b(?![^>]*\bscope="row")[^>]*>', tbody, re.I):
                    failures.append(f"{rel}: table {table_number} has a row header without scope=row")
        for honeypot_tag in re.findall(r'<input\b[^>]*class="honeypot"[^>]*>', text, re.I):
            honeypot_count += 1
            if 'tabindex="-1"' not in honeypot_tag or 'aria-hidden="true"' not in honeypot_tag:
                failures.append(f"{rel}: honeypot field is exposed to keyboard or assistive technology")
        if 'data-article' in text:
            if 'class="mobile-toc"' not in text or 'data-mobile-toc' not in text:
                failures.append(f"{rel}: article is missing mobile section navigation")
            elif '<details class="mobile-toc">' not in text or '<summary>Jump to a section</summary>' not in text:
                failures.append(f"{rel}: mobile section navigation is not a native disclosure")
            if 'data-copy-citation' not in text or 'data-citation-reviewed' not in text:
                failures.append(f"{rel}: article is missing the copy-citation control")
            if not re.search(r'Reviewed\s*<time datetime="\d{4}-\d{2}-\d{2}">[^<]+</time>', text):
                failures.append(f"{rel}: visible review date is not machine-readable")
            provenance = re.search(
                r'<p class="print-provenance">Big Bud Man · First published <time datetime="(\d{4}-\d{2}-\d{2})">([^<]+)</time> · Reviewed <time datetime="(\d{4}-\d{2}-\d{2})">([^<]+)</time> · <a href="([^"]+)">([^<]+)</a></p>',
                text,
            )
            if not provenance:
                failures.append(f"{rel}: article is missing print/PDF provenance")
            else:
                visible_review = re.search(r'Reviewed\s*<time datetime="(\d{4}-\d{2}-\d{2})">([^<]+)</time>', text)
                if not visible_review or provenance.group(3, 4) != visible_review.group(1, 2):
                    failures.append(f"{rel}: print/PDF review date differs from visible article date")
                if provenance.group(5) != parser.canonical or provenance.group(6) != parser.canonical:
                    failures.append(f"{rel}: print/PDF URL differs from the canonical URL")
        robots = next((item.get("content", "") for item in parser.meta if item.get("name") == "robots"), "")
        if rel.as_posix() in {"404.html", "thank-you/index.html"}:
            if "noindex" not in robots: failures.append(f"{rel}: utility page is indexable")
        elif "index" not in robots or "noindex" in robots:
            failures.append(f"{rel}: indexable page has invalid robots directive")
        required_social = {
            ("property", "og:title"), ("property", "og:description"), ("property", "og:url"),
            ("property", "og:image"), ("property", "og:image:width"), ("property", "og:image:height"),
            ("property", "og:image:alt"), ("name", "twitter:card"), ("name", "twitter:title"),
            ("name", "twitter:description"), ("name", "twitter:image"), ("name", "twitter:image:alt"),
        }
        for attr, value in required_social:
            if not any(item.get(attr) == value and item.get("content") for item in parser.meta):
                failures.append(f"{rel}: missing social metadata {value}")
        schemas = []
        for raw in parser.jsonld:
            try: schemas.append(json.loads(raw))
            except Exception as exc: failures.append(f"{rel}: invalid JSON-LD: {exc}")
        graph_schema = next((item for item in schemas if isinstance(item.get("@graph"), list)), None)
        graph_nodes = graph_schema.get("@graph", []) if graph_schema else []
        primary = next((item for item in graph_nodes if item.get("@type") == "Article"), None)
        if primary is None:
            primary = next((item for item in graph_nodes if item.get("@type") == "WebPage"), None)
        if primary is None:
            primary = next((item for item in schemas if item.get("@type") in {"Article", "WebPage"}), None)
        if primary is None:
            failures.append(f"{rel}: missing primary WebPage or Article schema")
        elif rel.as_posix() not in {"404.html", "thank-you/index.html"}:
            modified = primary.get("dateModified", "")
            try:
                modified_date = datetime.strptime(modified, "%Y-%m-%d")
                expected_sitemap_dates[parser.canonical] = modified
                if batch_date and modified_date > batch_date:
                    failures.append(f"{rel}: dateModified is after the current publication batch")
            except (TypeError, ValueError):
                failures.append(f"{rel}: primary schema has an invalid dateModified")
        if graph_schema:
            graph_ids = [item.get("@id") for item in graph_nodes if item.get("@id")]
            duplicate_graph_ids = [value for value, count in Counter(graph_ids).items() if count > 1]
            if duplicate_graph_ids:
                failures.append(f"{rel}: duplicate JSON-LD @id values: {', '.join(sorted(duplicate_graph_ids))}")
            canonical_value = parser.canonical
            required_ids = {
                f"https://bigbudman.com/#website": "WebSite",
                f"{canonical_value}#webpage": "WebPage",
            }
            nodes_by_id = {item.get("@id"): item for item in graph_nodes if item.get("@id")}
            for node_id, node_type in required_ids.items():
                if nodes_by_id.get(node_id, {}).get("@type") != node_type:
                    failures.append(f"{rel}: missing {node_type} node {node_id}")
            publisher_node = nodes_by_id.get("https://bigbudman.com/#organization", {})
            if rel.as_posix() in {"about/index.html", "editorial-policy/index.html"}:
                publisher_types = publisher_node.get("@type", [])
                if not isinstance(publisher_types, list) or set(publisher_types) != {"Organization", "NewsMediaOrganization"}:
                    failures.append(f"{rel}: trust surface does not identify the publisher as an Organization and NewsMediaOrganization")
                trust_urls = {
                    "publishingPrinciples": "https://bigbudman.com/editorial-policy/",
                    "ethicsPolicy": "https://bigbudman.com/editorial-policy/",
                    "correctionsPolicy": "https://bigbudman.com/editorial-policy/",
                    "masthead": "https://bigbudman.com/about/",
                    "ownershipFundingInfo": "https://bigbudman.com/about/#ownership",
                }
                for field, expected in trust_urls.items():
                    if publisher_node.get(field) != expected:
                        failures.append(f"{rel}: publisher {field} does not match the visible trust surface")
            elif publisher_node.get("@type") != "Organization":
                failures.append(f"{rel}: missing Organization node https://bigbudman.com/#organization")
            if 'property="og:type" content="article"' in text:
                article_id = f"{canonical_value}#article"
                webpage_id = f"{canonical_value}#webpage"
                article_node = nodes_by_id.get(article_id, {})
                webpage_node = nodes_by_id.get(webpage_id, {})
                if article_node.get("@type") != "Article": failures.append(f"{rel}: missing separate Article node")
                if webpage_node.get("mainEntity", {}).get("@id") != article_id: failures.append(f"{rel}: WebPage mainEntity does not identify Article")
                if article_node.get("mainEntityOfPage", {}).get("@id") != webpage_id: failures.append(f"{rel}: Article mainEntityOfPage does not identify WebPage")
        elif schemas:
            failures.append(f"{rel}: primary structured data is not an @graph")
        if primary and primary.get("@type") == "Article":
            for field in ("author", "datePublished", "dateModified", "image", "mainEntityOfPage", "inLanguage", "publisher"):
                if not primary.get(field): failures.append(f"{rel}: Article schema missing {field}")
            if "<" in primary.get("headline", ""): failures.append(f"{rel}: Article headline contains HTML")
            review_match = re.search(r'Reviewed\s*<time datetime="([^"]+)">', text)
            if review_match and review_match.group(1) != primary.get("dateModified"):
                failures.append(f"{rel}: visible review date does not match Article dateModified")
            source_review_labels = re.findall(r'<p[^>]*>\s*Sources (?:reviewed|checked)\s+([^.<]+)', text, re.I)
            for source_review_label in source_review_labels:
                try:
                    source_review_date = datetime.strptime(source_review_label.strip(), "%B %d, %Y")
                    article_review_date = datetime.strptime(primary.get("dateModified", ""), "%Y-%m-%d")
                except (TypeError, ValueError):
                    failures.append(f"{rel}: invalid visible source-review date: {source_review_label.strip()}")
                    continue
                if source_review_date > article_review_date:
                    failures.append(f"{rel}: source-review date is later than Article dateModified")
                if batch_date and source_review_date > batch_date:
                    failures.append(f"{rel}: source-review date is after the current publication batch")
                if batch_date and source_review_date < batch_date - timedelta(days=366):
                    failures.append(f"{rel}: visible source-review date is more than 366 days older than the current publication batch")
            visible_citations: list[str] = []
            for source_block in re.findall(r'<div class="official-links"[^>]*>(.*?)</div>', text, re.I | re.S):
                for source_url in re.findall(r'<a[^>]+href="(https?://[^"]+)"', source_block, re.I):
                    if source_url not in visible_citations:
                        visible_citations.append(source_url)
            schema_citations = primary.get("citation", [])
            if isinstance(schema_citations, str):
                schema_citations = [schema_citations]
            if not isinstance(schema_citations, list):
                failures.append(f"{rel}: Article citation must be a URL list")
            elif schema_citations != visible_citations:
                failures.append(f"{rel}: Article citations do not exactly match visible official-source links")
            elif any(not isinstance(url, str) or not url.startswith("https://") for url in schema_citations):
                failures.append(f"{rel}: Article citation contains a non-HTTPS or invalid URL")
        breadcrumb_nodes = [item for item in graph_nodes if item.get("@type") == "BreadcrumbList"]
        breadcrumb_nodes.extend(item for item in schemas if item.get("@type") == "BreadcrumbList")
        if rel.as_posix() not in {"404.html", "thank-you/index.html"}:
            if len(breadcrumb_nodes) != 1:
                failures.append(f"{rel}: expected one canonical BreadcrumbList, found {len(breadcrumb_nodes)}")
            else:
                trail = breadcrumb_nodes[0].get("itemListElement", [])
                positions = [item.get("position") for item in trail]
                if not trail or positions != list(range(1, len(trail) + 1)):
                    failures.append(f"{rel}: BreadcrumbList positions are missing or noncontiguous")
                elif trail[0].get("name") != "Home" or trail[0].get("item") != "https://bigbudman.com/":
                    failures.append(f"{rel}: BreadcrumbList does not begin at the canonical home page")
                elif trail[-1].get("item") != parser.canonical:
                    failures.append(f"{rel}: BreadcrumbList does not end at the page canonical")
                webpage_node = next((item for item in graph_nodes if item.get("@type") == "WebPage"), {})
                if webpage_node.get("breadcrumb", {}).get("@id") != breadcrumb_nodes[0].get("@id"):
                    failures.append(f"{rel}: WebPage does not identify its BreadcrumbList node")
        if rel.as_posix().startswith("strains/") and rel.as_posix() != "strains/index.html":
            has_representative_photo = "REPRESENTATIVE PHOTO" in text and "not proof of cultivar identity" in text
            has_withheld_photo = "IMAGE WITHHELD" in text and "No verified cultivar photograph" in text
            if not (has_representative_photo or has_withheld_photo):
                failures.append(f"{rel}: missing representative-photo disclosure")
        if "href=\"javascript:" in text.lower(): failures.append(f"{rel}: javascript link")
        for src, alt in parser.images:
            if alt is None: failures.append(f"{rel}: image {src} missing alt")
            if src.lower().endswith(".webp") and not (alt or "").strip(): failures.append(f"{rel}: editorial photo {src} has empty alt text")
        for image in parser.image_attrs:
            src = image.get("src", "")
            if not image.get("width") or not image.get("height"): failures.append(f"{rel}: image {src} missing intrinsic dimensions")
            if image.get("decoding") != "async": failures.append(f"{rel}: image {src} missing async decoding")
            if not src.endswith("logo-full.webp") and image.get("loading") not in {"lazy", "eager"}:
                failures.append(f"{rel}: image {src} missing loading hint")
        brand_roles = {
            "header": (r'<a class="brand brand--lockup"[^>]*>\s*(<img\b[^>]*>)', "eager", "high"),
            "footer": (r'<a class="brand brand--footer"[^>]*>\s*(<img\b[^>]*>)', "lazy", None),
            "age gate": (r'<section class="age-gate".*?<div class="age-card"[^>]*>\s*(<img\b[^>]*>)', "eager", "high"),
        }
        for role, (pattern, loading, priority) in brand_roles.items():
            match = re.search(pattern, text, re.I | re.S)
            if not match:
                failures.append(f"{rel}: missing {role} brand image")
                continue
            tag = match.group(1)
            if f'loading="{loading}"' not in tag:
                failures.append(f"{rel}: {role} brand image must use loading={loading}")
            if 'decoding="async"' not in tag:
                failures.append(f"{rel}: {role} brand image must decode asynchronously")
            if not all(marker in tag for marker in ('width="920"', 'height="499"')):
                failures.append(f"{rel}: {role} brand image is missing stable intrinsic dimensions")
            if priority and f'fetchpriority="{priority}"' not in tag:
                failures.append(f"{rel}: {role} brand image must use fetchpriority={priority}")
            if not priority and 'fetchpriority=' in tag:
                failures.append(f"{rel}: {role} brand image must not compete with high-priority content")
        if re.search(r'<div\b(?=[^>]*\bclass=["\'][^"\']*\bcomparison-table\b)(?=[^>]*\btabindex=["\']0["\'])[^>]*>\s*<table\b(?=[^>]*\btabindex=["\']0["\'])', text, re.I):
            failures.append(f"{rel}: responsive table has redundant nested focus targets")
        for region in re.findall(r'<div\b(?=[^>]*\bclass=["\'][^"\']*\bcomparison-table\b)[^>]*>', text, re.I):
            if not re.search(r'\btabindex=["\']0["\']', region) or not re.search(r'\brole=["\']region["\']', region) or not re.search(r'\baria-labelledby=["\'][^"\']+["\']', region):
                failures.append(f"{rel}: responsive table wrapper is not a named keyboard-scroll region")
        for target in parser.links:
            local = resolve_local(page, target)
            if local is not None and not local.exists(): failures.append(f"{rel}: broken local reference {target}")
            parts = urlsplit(target)
            if parts.fragment and not parts.scheme and not target.startswith(("//", "mailto:", "tel:", "javascript:", "data:")):
                fragment_page = local if parts.path else page
                if fragment_page is not None and fragment_page.exists() and fragment_page.suffix == ".html":
                    fragment = unquote(parts.fragment)
                    if fragment not in document_ids(fragment_page):
                        failures.append(f"{rel}: broken local fragment {target}")
            if local is not None and local.exists() and local.name == "index.html":
                target_rel = local.relative_to(ROOT).as_posix()
                target_url = "/" if target_rel == "index.html" else f"/{target_rel[:-10]}"
                incoming[target_url] = incoming.get(target_url, 0) + 1
                source_rel = rel.as_posix()
                if source_rel not in {"site-index/index.html", "updates/index.html"} and source_rel != target_rel:
                    incoming_sources.setdefault(target_url, set()).add(source_rel)
        for anchor in parser.anchor_attrs:
            target = anchor.get("href", "") or ""
            parts = urlsplit(target)
            if parts.scheme not in {"http", "https"} or parts.netloc.lower() == "bigbudman.com":
                continue
            if parts.scheme != "https":
                failures.append(f"{rel}: external source link does not use HTTPS: {target}")
            relationships = set((anchor.get("rel") or "").lower().split())
            if "noopener" not in relationships:
                failures.append(f"{rel}: external source link is missing rel=noopener: {target}")
            if (anchor.get("target") or "").lower() == "_blank" and "noreferrer" not in relationships:
                failures.append(f"{rel}: target=_blank external link is missing rel=noreferrer: {target}")
        for action in parser.forms:
            if action and not action.startswith("https://formsubmit.co/"): failures.append(f"{rel}: unexpected form action {action}")
        if rel.as_posix() not in {"404.html", "thank-you/index.html"}:
            if 'aria-current="page"' not in text:
                failures.append(f"{rel}: missing semantic current-page navigation")
            if '<nav class="container breadcrumbs"' in text and not re.search(r'<nav class="container breadcrumbs"[^>]*>.*?<span aria-current="page">[^<]+</span>', text, re.S):
                failures.append(f"{rel}: breadcrumb does not identify the current page")
            is_collection_detail = rel.as_posix() != "guides/cannabis-terms-label-lab-glossary/index.html" and any(rel.as_posix().startswith(f"{section}/") and rel.as_posix() != f"{section}/index.html" for section in ("guides", "gear", "strains", "legal"))
            if is_collection_detail and 'aria-current="location"' not in text:
                failures.append(f"{rel}: collection navigation does not identify the current location")
        # Article publication history must be equally visible to readers,
        # printers, metadata consumers, and structured-data consumers.
        if 'property="article:published_time"' in text:
            published_match = re.search(r'property="article:published_time" content="(\d{4}-\d{2}-\d{2})"', text)
            modified_match = re.search(r'property="article:modified_time" content="(\d{4}-\d{2}-\d{2})"', text)
            schema_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
            if not published_match or not modified_match or not schema_match:
                failures.append(f"{rel}: incomplete article publication-history metadata")
            else:
                published_iso = published_match.group(1)
                modified_iso = modified_match.group(1)
                if published_iso > modified_iso:
                    failures.append(f"{rel}: publication date is after review date")
                if f'First published <time datetime="{published_iso}">' not in text:
                    failures.append(f"{rel}: visible first-published date does not match metadata")
                if f'Reviewed <time datetime="{modified_iso}">' not in text:
                    failures.append(f"{rel}: visible reviewed date does not match metadata")
                if not re.search(rf'<p class="print-provenance">.*First published <time datetime="{published_iso}">.*Reviewed <time datetime="{modified_iso}">', text, re.S):
                    failures.append(f"{rel}: print provenance does not preserve both publication dates")
                try:
                    schema = json.loads(schema_match.group(1))
                    article = next((node for node in schema.get("@graph", []) if node.get("@type") == "Article"), None)
                    if not article or article.get("datePublished") != published_iso or article.get("dateModified") != modified_iso:
                        failures.append(f"{rel}: Article schema publication history does not match metadata")
                except Exception as exc:
                    failures.append(f"{rel}: invalid publication-history schema: {exc}")
        if rel.as_posix() in batch_paths:
            manifest_item = batch_paths[rel.as_posix()]
            visible = re.sub(r"<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<[^>]+>", " ", text, flags=re.I | re.S)
            words = re.findall(r"\b[\w’'-]+\b", visible)
            if manifest_item.get("department") in {"guides", "gear", "commercial"} and len(words) < 850:
                failures.append(f"{rel}: current article has only {len(words)} visible words")
            if manifest_item.get("department") in {"guides", "gear", "commercial", "strains"}:
                expected_source_date = batch_date.strftime("%B %d, %Y").replace(" 0", " ") if batch_date else ""
                current_source_dates = [value.strip() for value in re.findall(r'<p[^>]*>\s*Sources (?:reviewed|checked)\s+([^.<]+)', text, re.I)]
                if expected_source_date not in current_source_dates:
                    failures.append(f"{rel}: active release page does not show a source-review date equal to the publication batch")
            local_anchors = [href for href in parser.anchors if resolve_local(page, href) is not None]
            if len(local_anchors) < 3: failures.append(f"{rel}: fewer than three meaningful internal links")
            for marker in ('property="og:title"', 'property="og:description"', 'property="og:url"', 'property="og:image"', 'name="twitter:card"'):
                if marker not in text: failures.append(f"{rel}: missing social metadata marker {marker}")
            schema_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
            if not schema_match:
                failures.append(f"{rel}: missing JSON-LD")
            else:
                try:
                    schema = json.loads(schema_match.group(1))
                    if manifest_item.get("department") in {"guides", "gear", "commercial"}:
                        expected_date = batch_date.strftime("%Y-%m-%d") if batch_date else ""
                        article_schema = next((node for node in schema.get("@graph", []) if node.get("@type") == "Article"), None)
                        if article_schema is None: failures.append(f"{rel}: JSON-LD graph has no Article")
                        elif article_schema.get("dateModified") != expected_date: failures.append(f"{rel}: wrong JSON-LD dateModified")
                        if article_schema and article_schema.get("datePublished") and article_schema.get("datePublished") > expected_date: failures.append(f"{rel}: JSON-LD publication date is after the current batch")
                        if f'property="article:modified_time" content="{expected_date}"' not in text: failures.append(f"{rel}: wrong article:modified_time")
                except Exception as exc:
                    failures.append(f"{rel}: invalid JSON-LD: {exc}")
        if re.search(r'href="https?://[^\"]*(?:amazon\.|amzn\.|[?&](?:tag|aff(?:iliate)?_?id)=)', text, re.I):
            failures.append(f"{rel}: affiliate-looking URL present without an approved repository configuration")

    if honeypot_count != 6:
        failures.append(f"Expected six protected newsletter/contact honeypots, found {honeypot_count}")

    # Public inventory claims are part of the release contract. Derive the
    # counts from the generated publication rather than trusting yesterday's
    # README summary after a new page or collection card is added.
    try:
        readme = (REPOSITORY / "README.md").read_text(encoding="utf-8")
        documented_match = re.search(
            r"- (\d+) indexable pages, including (\d+) strain field notes, "
            r"(\d+) state-law guides, (\d+) practical guide-library entries, "
            r"(\d+) gear guides,",
            readme,
        )
        if not documented_match:
            raise ValueError("README publication inventory line is missing or malformed")
        documented = tuple(int(value) for value in documented_match.groups())

        def collection_count(path: str) -> int:
            markup = (ROOT / path).read_text(encoding="utf-8")
            marker = "data-guide-card" if path.startswith("guides/") else "data-gear-card"
            return len(re.findall(rf"\b{marker}\b", markup, re.I))

        state_count = len(re.findall(
            r"\bdata-state-card\b",
            (ROOT / "legal/index.html").read_text(encoding="utf-8"),
        ))
        actual = (
            len(expected_sitemap),
            len(list(ROOT.glob("strains/*/index.html"))),
            state_count,
            collection_count("guides/index.html"),
            collection_count("gear/index.html"),
        )
        if documented != actual:
            labels = ("indexable", "strain", "state-law", "guide-library", "gear")
            differences = [
                f"{label}: README {claimed}, generated {found}"
                for label, claimed, found in zip(labels, documented, actual)
                if claimed != found
            ]
            failures.append("README publication inventory mismatch: " + "; ".join(differences))
    except Exception as exc:
        failures.append(f"Cannot verify README publication inventory: {exc}")

    try:
        tree = ET.parse(ROOT / "sitemap.xml")
        ns = {"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap_nodes = tree.findall(".//s:url", ns)
        sitemap_pairs = []
        for node in sitemap_nodes:
            loc = node.findtext("s:loc", default="", namespaces=ns)
            lastmod = node.findtext("s:lastmod", default="", namespaces=ns)
            sitemap_pairs.append((loc, lastmod))
            try:
                parsed_lastmod = datetime.strptime(lastmod, "%Y-%m-%d")
                if batch_date and parsed_lastmod > batch_date:
                    failures.append(f"Sitemap has a future lastmod for {loc}: {lastmod}")
            except ValueError:
                failures.append(f"Sitemap has an invalid lastmod for {loc}: {lastmod or '(missing)'}")
        sitemap_urls = {loc for loc, _ in sitemap_pairs}
        if len(sitemap_pairs) != len(sitemap_urls):
            failures.append("Sitemap contains duplicate loc records")
        if sitemap_urls != expected_sitemap:
            missing = expected_sitemap - sitemap_urls
            extra = sitemap_urls - expected_sitemap
            if missing: failures.append("Sitemap missing: " + ", ".join(sorted(missing)))
            if extra: failures.append("Sitemap extra: " + ", ".join(sorted(extra)))
        sitemap_dates = dict(sitemap_pairs)
        for loc, expected_date in expected_sitemap_dates.items():
            if sitemap_dates.get(loc) != expected_date:
                failures.append(f"Sitemap lastmod mismatch for {loc}: expected {expected_date}, found {sitemap_dates.get(loc, '(missing)')}")
        freshness_surfaces = batch.get("freshness_surfaces", {})
        if not isinstance(freshness_surfaces, dict) or not freshness_surfaces:
            failures.append("Publication manifest is missing the release freshness contract")
        else:
            batch_iso = batch_date.strftime("%Y-%m-%d") if batch_date else ""
            for surface_url, expected_date in freshness_surfaces.items():
                parsed = urlsplit(surface_url)
                if parsed.scheme != "https" or parsed.netloc != "bigbudman.com":
                    failures.append(f"Freshness surface is not a canonical HTTPS URL: {surface_url}")
                    continue
                if expected_date != batch_iso:
                    failures.append(f"Freshness surface date does not match the current release: {surface_url} has {expected_date}")
                route = parsed.path.lstrip("/")
                surface_path = ROOT / ("index.html" if route == "" else (route + "index.html") if route.endswith("/") else route)
                if not surface_path.exists():
                    failures.append(f"Freshness surface does not resolve to a generated page: {surface_url}")
                    continue
                surface_parser = Inspector()
                surface_parser.feed(surface_path.read_text(encoding="utf-8"))
                surface_nodes = []
                for raw in surface_parser.jsonld:
                    try:
                        payload = json.loads(raw)
                        surface_nodes.extend(payload.get("@graph", []))
                    except Exception:
                        continue
                primary_node = next((node for node in surface_nodes if node.get("@type") == "Article"), None)
                if primary_node is None:
                    primary_node = next((node for node in surface_nodes if node.get("@type") == "WebPage"), None)
                if not primary_node or primary_node.get("dateModified") != expected_date:
                    found = primary_node.get("dateModified", "(missing)") if primary_node else "(missing primary schema)"
                    failures.append(f"Freshness schema mismatch for {surface_url}: expected {expected_date}, found {found}")
                if sitemap_dates.get(surface_url) != expected_date:
                    failures.append(f"Freshness sitemap mismatch for {surface_url}: expected {expected_date}, found {sitemap_dates.get(surface_url, '(missing)')}")
        if (ROOT / "index.php").read_bytes() != (ROOT / "sitemap.xml").read_bytes():
            failures.append("Legacy Search Console sitemap payload differs from canonical sitemap.xml")
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        sitemap_directives = re.findall(r"^Sitemap:\s*(\S+)\s*$", robots, re.M | re.I)
        expected_directives = ["https://bigbudman.com/sitemap.xml", "https://bigbudman.com/sitemap-index.xml"]
        if sitemap_directives != expected_directives:
            failures.append(f"robots.txt must name the canonical HTTPS sitemap and sitemap index exactly once in order; found {sitemap_directives}")
        index_tree = ET.parse(ROOT / "sitemap-index.xml")
        index_ns = {"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
        index_nodes = index_tree.findall(".//s:sitemap", index_ns)
        expected_child_locs = [f"https://bigbudman.com/sitemap-{name}.xml" for name in ("core", "guides", "gear", "legal", "strains")]
        index_locs = [node.findtext("s:loc", default="", namespaces=index_ns) for node in index_nodes]
        if index_locs != expected_child_locs:
            failures.append(f"Sitemap index must list the five section sitemap URLs in canonical order; found {index_locs}")
        if any(node.find("s:lastmod", index_ns) is not None for node in index_nodes):
            failures.append("Sitemap index must not publish untracked sitemap-file lastmod dates")
        if '<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>' not in (ROOT / "sitemap-index.xml").read_text(encoding="utf-8"):
            failures.append("Sitemap index is missing its human-readable view")
        child_sets = {}
        for child_loc in expected_child_locs:
            child_name = child_loc.rsplit("/", 1)[-1]
            child_tree = ET.parse(ROOT / child_name)
            child_pairs = [
                (
                    node.findtext("s:loc", default="", namespaces=ns),
                    node.findtext("s:lastmod", default="", namespaces=ns),
                )
                for node in child_tree.findall(".//s:url", ns)
            ]
            child_urls = {loc for loc, _ in child_pairs}
            if len(child_pairs) != len(child_urls):
                failures.append(f"{child_name} contains duplicate URL records")
            child_sets[child_name] = child_urls
            for loc, lastmod in child_pairs:
                if sitemap_dates.get(loc) != lastmod:
                    failures.append(f"{child_name} lastmod differs from the aggregate sitemap for {loc}")
        child_union = set().union(*child_sets.values())
        child_total = sum(len(urls) for urls in child_sets.values())
        if child_union != sitemap_urls or child_total != len(child_union):
            failures.append("Section sitemaps must be non-overlapping and in exact URL-set parity with the aggregate sitemap")
        expected_child_sets = {
            "sitemap-guides.xml": {url for url in sitemap_urls if urlsplit(url).path.startswith("/guides/")},
            "sitemap-gear.xml": {url for url in sitemap_urls if urlsplit(url).path.startswith("/gear/")},
            "sitemap-legal.xml": {url for url in sitemap_urls if urlsplit(url).path.startswith("/legal/")},
            "sitemap-strains.xml": {url for url in sitemap_urls if urlsplit(url).path.startswith("/strains/")},
        }
        expected_child_sets["sitemap-core.xml"] = sitemap_urls - set().union(*expected_child_sets.values())
        for name, expected_urls in expected_child_sets.items():
            if child_sets.get(name) != expected_urls:
                failures.append(f"{name} does not match its canonical section URL set")
    except Exception as exc:
        failures.append(f"Invalid sitemap.xml: {exc}")

    try:
        search_raw = (ROOT / "assets/js/search-index.js").read_text(encoding="utf-8").strip()
        prefix = "window.BBM_SEARCH_INDEX = "
        if not search_raw.startswith(prefix) or not search_raw.endswith(";"):
            raise ValueError("unexpected assignment wrapper")
        search_items = json.loads(search_raw[len(prefix):-1])
        search_urls = {item["url"] for item in search_items}
        if search_urls != expected_search:
            failures.append(f"Search index URL set mismatch: expected {len(expected_search)}, found {len(search_urls)}")
        if len(search_items) != len(search_urls):
            failures.append("Search index contains duplicate URL records")
        for item in search_items:
            route = item.get("url", "")
            canonical_url = "https://bigbudman.com/" if route == "/" else f"https://bigbudman.com{route}"
            expected_date = expected_sitemap_dates.get(canonical_url, "")
            actual_date = item.get("updated", "")
            actual_label = item.get("updatedLabel", "")
            try:
                parsed_date = datetime.strptime(actual_date, "%Y-%m-%d")
            except ValueError:
                failures.append(f"Search index has an invalid review date for {route}: {actual_date or '(missing)'}")
                continue
            expected_label = parsed_date.strftime("%B %d, %Y").replace(" 0", " ")
            if actual_date != expected_date:
                failures.append(f"Search review date mismatch for {route}: expected {expected_date}, found {actual_date}")
            if actual_label != expected_label:
                failures.append(f"Search review label mismatch for {route}: expected {expected_label}, found {actual_label or '(missing)'}")
        if not any(item.get("url") == "/strains/lantz/" and "lance" in item.get("keywords", "").lower() for item in search_items):
            failures.append("Search index is missing the Lance alias for Lantz")
    except Exception as exc:
        failures.append(f"Invalid search index: {exc}")

    try:
        inventory = json.loads((ROOT / "content-inventory.json").read_text(encoding="utf-8"))
        records = inventory.get("pages", [])
        inventory_urls = [item.get("url", "") for item in records]
        inventory_titles = [item.get("title", "") for item in records]
        if inventory.get("generated") != batch.get("publication_date"):
            failures.append("Content inventory date does not match the current publication batch")
        if inventory.get("page_count") != len(records):
            failures.append("Content inventory page_count does not match its records")
        if len(inventory_urls) != len(set(inventory_urls)):
            failures.append("Content inventory contains duplicate canonical URLs")
        if len(inventory_titles) != len(set(inventory_titles)):
            failures.append("Content inventory contains duplicate titles")
        if set(inventory_urls) != expected_sitemap:
            failures.append(f"Content inventory URL set mismatch: expected {len(expected_sitemap)}, found {len(set(inventory_urls))}")
        for item in records:
            url = item.get("url", "")
            for field in ("slug", "title", "topic", "core_angle", "department", "published", "updated"):
                if not item.get(field):
                    failures.append(f"Content inventory has a blank {field} for {url or '(missing URL)'}")
            if item.get("updated") != expected_sitemap_dates.get(url):
                failures.append(f"Content inventory review date mismatch for {url}: expected {expected_sitemap_dates.get(url, '(missing)')}, found {item.get('updated', '(missing)')}")
            for field in ("contextual_inlinks", "contextual_outlinks"):
                links = item.get(field)
                if not isinstance(links, list) or len(links) != len(set(links)):
                    failures.append(f"Content inventory has an invalid {field} list for {url}")
                    continue
                unknown = set(links) - expected_sitemap
                if unknown:
                    failures.append(f"Content inventory {field} for {url} contains unknown URLs: {', '.join(sorted(unknown))}")
            if url != "https://bigbudman.com/" and not item.get("contextual_inlinks"):
                failures.append(f"Content inventory exposes an isolated canonical page: {url}")
        if '../content-inventory.json' not in (ROOT / "site-index/index.html").read_text(encoding="utf-8"):
            failures.append("Site index does not expose the machine-readable content inventory")
    except Exception as exc:
        failures.append(f"Invalid content inventory: {exc}")

    for route in sorted(expected_search):
        if route.startswith(("/strains/", "/legal/")) and route not in {"/strains/", "/legal/"} and incoming.get(route, 0) < 2:
            failures.append(f"{route}: fewer than two internal links")
        if route.startswith(("/guides/", "/gear/")) and route not in {"/guides/", "/gear/"} and len(incoming_sources.get(route, set())) < 2:
            failures.append(f"{route}: fewer than two distinct contextual or collection source pages")

    try:
        strain_hub = (ROOT / "strains/index.html").read_text(encoding="utf-8")
        expected_strain_cards = len(list((ROOT / "strains").glob("*/index.html")))
        if strain_hub.count("data-strain-card") != expected_strain_cards:
            failures.append(f"Strain hub does not match its {expected_strain_cards} detail pages")
        for marker in ('data-cannabinoid-filter="cbd"', 'data-cannabinoid-filter="cbg"', 'data-cannabinoid-filter="ratio"', 'lance ridgeline lantz'):
            if marker not in strain_hub: failures.append(f"Strain hub is missing expected marker: {marker}")
    except Exception as exc:
        failures.append(f"Invalid strain hub: {exc}")

    try:
        guides_hub = (ROOT / "guides/index.html").read_text(encoding="utf-8")
        guide_routes = re.findall(r'class="library-card"[^>]*href="([^"]+)"', guides_hub)
        guide_page = ROOT / "guides/index.html"
        hub_guide_files = {resolve_local(guide_page, href).relative_to(ROOT).as_posix() for href in guide_routes if resolve_local(guide_page, href) and resolve_local(guide_page, href).relative_to(ROOT).as_posix().startswith("guides/")}
        actual_guide_files = {path.relative_to(ROOT).as_posix() for path in (ROOT / "guides").glob("*/index.html")}
        if len(guide_routes) != len(set(guide_routes)) or hub_guide_files != actual_guide_files:
            failures.append(f"Guide hub/source mismatch: {len(hub_guide_files)} cards for {len(actual_guide_files)} detail pages")
        semantic_dates = re.findall(r'class="library-card__reviewed">Reviewed <time datetime="\d{4}-\d{2}-\d{2}">[^<]+</time>', guides_hub)
        if len(semantic_dates) != len(guide_routes):
            failures.append(f"Guide hub has {len(semantic_dates)} semantic review dates for {len(guide_routes)} cards")
        for marker in ("cbn-products-label-evidence-guide/", "cannabis-social-hosting-guest-safety-plan/", "Cannabis flower buying checklist", "cannabis-claim-fact-check-worksheet/", "Edible labels, timing, and buying", "Store cannabis safely by product type", "Tolerance, dependence, and withdrawal", "Rebuild the product", "cannabis-warning-symbol-package-icon-guide/"):
            if marker not in guides_hub:
                failures.append(f"Guide hub is missing required discovery marker: {marker}")
    except Exception as exc:
        failures.append(f"Invalid guide hub: {exc}")

    try:
        gear_hub = (ROOT / "gear/index.html").read_text(encoding="utf-8")
        gear_routes = re.findall(r'data-gear-card[^>]*[^>]*href="([^"]+)"|href="([^"]+)"[^>]*data-gear-card', gear_hub)
        gear_hrefs = [left or right for left, right in gear_routes]
        gear_page = ROOT / "gear/index.html"
        hub_gear_files = {resolve_local(gear_page, href).relative_to(ROOT).as_posix() for href in gear_hrefs if resolve_local(gear_page, href)}
        actual_gear_files = {path.relative_to(ROOT).as_posix() for path in (ROOT / "gear").glob("*/index.html")}
        if len(gear_hrefs) != len(set(gear_hrefs)) or hub_gear_files != actual_gear_files:
            failures.append(f"Gear hub/source mismatch: {len(hub_gear_files)} cards for {len(actual_gear_files)} detail pages")
        if f'{len(actual_gear_files)} INDEPENDENT ACCESSORY GUIDES' not in gear_hub or f'All {len(actual_gear_files)}' not in gear_hub:
            failures.append("Gear hub displayed totals do not match generated gear detail pages")
    except Exception as exc:
        failures.append(f"Invalid gear hub: {exc}")

    try:
        legal_hub = (ROOT / "legal/index.html").read_text(encoding="utf-8")
        if legal_hub.count("data-state-card") != 50: failures.append("Legal hub does not contain exactly 50 state cards")
        for marker in ('data-state-filter="adult"', 'data-state-filter="medical"', 'data-state-filter="limited"', 'data-state-filter="restricted"', 'HUB UPDATED', 'id="which-rules"', 'cannabis-federal-property-rules-guide/'):
            if marker not in legal_hub: failures.append(f"Legal hub is missing expected marker: {marker}")
        if len(re.findall(r'State review · <time datetime="\d{4}-\d{2}-\d{2}">', legal_hub)) != 50:
            failures.append("Legal hub must show a state-review date for each of its 50 cards")
        if "Most amended restrictions are scheduled to apply December 11" in legal_hub:
            failures.append("Legal hub still describes the elapsed December 2026 hemp transition as upcoming")
        state_routes = {f"legal/{state}/index.html" for state in [
            "alabama","alaska","arizona","arkansas","california","colorado","connecticut","delaware","florida","georgia","hawaii","idaho","illinois","indiana","iowa","kansas","kentucky","louisiana","maine","maryland","massachusetts","michigan","minnesota","mississippi","missouri","montana","nebraska","nevada","new-hampshire","new-jersey","new-mexico","new-york","north-carolina","north-dakota","ohio","oklahoma","oregon","pennsylvania","rhode-island","south-carolina","south-dakota","tennessee","texas","utah","vermont","virginia","washington","west-virginia","wisconsin","wyoming"
        ]}
        actual_routes = {path.relative_to(ROOT).as_posix() for path in (ROOT/"legal").glob("*/index.html")}
        if not state_routes.issubset(actual_routes): failures.append("Legal library is missing state routes: " + ", ".join(sorted(state_routes-actual_routes)))
    except Exception as exc:
        failures.append(f"Invalid legal hub: {exc}")

    for required in ["CNAME","robots.txt","sitemap.xml","sitemap-index.xml","sitemap-core.xml","sitemap-guides.xml","sitemap-gear.xml","sitemap-legal.xml","sitemap-strains.xml","sitemap.xsl","index.php","feed.xml","site.webmanifest","publication-manifest.json","content-inventory.json","release-source-ledger.json","discovery-status.json","site-index/index.html","updates/index.html","assets/css/styles.css","assets/js/app.js","assets/js/app-20261110.js","assets/js/app-20261111.js","assets/js/app-20261129.js","assets/js/search-index.js","assets/images/og-card.png","assets/images/logo-full.webp","assets/images/logo-mark.svg","assets/images/strain-cbd-flower.webp","assets/images/strain-balanced-cannabinoids.webp"]:
        if not (ROOT/required).exists(): failures.append(f"Missing required file: {required}")
    try:
        sitemap_bytes = (ROOT / "sitemap.xml").read_bytes()
        sitemap_index_bytes = (ROOT / "sitemap-index.xml").read_bytes()
        sitemap_text = sitemap_bytes.decode("utf-8")
        discovery_status = json.loads((ROOT / "discovery-status.json").read_text(encoding="utf-8"))
        sitemap_url_count = sitemap_text.count("<url>")
        if '<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>' not in sitemap_text:
            failures.append("Canonical sitemap does not expose its human-readable stylesheet")
        expected_release_date = batch.get("publication_date")
        if (
            discovery_status.get("generated") != expected_release_date
            or discovery_status.get("canonical_sitemap") != "https://bigbudman.com/sitemap.xml"
            or discovery_status.get("sitemap_index") != "https://bigbudman.com/sitemap-index.xml"
            or discovery_status.get("canonical_url_count") != sitemap_url_count
            or discovery_status.get("sitemap_sha256") != hashlib.sha256(sitemap_bytes).hexdigest()
            or discovery_status.get("sitemap_index_sha256") != hashlib.sha256(sitemap_index_bytes).hexdigest()
            or discovery_status.get("legacy_sitemap_sha256") != hashlib.sha256((ROOT / "index.php").read_bytes()).hexdigest()
            or discovery_status.get("search_index_url_count") != len(expected_search)
            or discovery_status.get("search_index_sha256") != hashlib.sha256((ROOT / "assets/js/search-index.js").read_bytes()).hexdigest()
            or discovery_status.get("content_inventory_url_count") != len(expected_sitemap)
            or discovery_status.get("content_inventory_sha256") != hashlib.sha256((ROOT / "content-inventory.json").read_bytes()).hexdigest()
            or discovery_status.get("release_source_ledger") != "https://bigbudman.com/release-source-ledger.json"
            or discovery_status.get("release_source_ledger_sha256") != hashlib.sha256((ROOT / "release-source-ledger.json").read_bytes()).hexdigest()
            or discovery_status.get("robots_sitemap_declarations") != ["Sitemap: https://bigbudman.com/sitemap.xml", "Sitemap: https://bigbudman.com/sitemap-index.xml"]
            or discovery_status.get("legacy_payload_matches_canonical") is not True
        ):
            failures.append("Discovery status does not match the canonical sitemap evidence")
        expected_sections = []
        for name in ("core", "guides", "gear", "legal", "strains"):
            path = ROOT / f"sitemap-{name}.xml"
            expected_sections.append({
                "name": name,
                "url": f"https://bigbudman.com/sitemap-{name}.xml",
                "url_count": path.read_text(encoding="utf-8").count("<url>"),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            })
        if discovery_status.get("section_sitemaps") != expected_sections or sum(item["url_count"] for item in expected_sections) != sitemap_url_count:
            failures.append("Discovery status section-sitemap counts or hashes do not match the generated files")
        source_ledger = json.loads((ROOT / "release-source-ledger.json").read_text(encoding="utf-8"))
        ledger_entries = source_ledger.get("entries", [])
        manifest_pages = {entry.get("url") for entry in batch.get("pages", [])}
        manifest_pages.update(entry.get("url") for entry in batch.get("improved_pages", []))
        ledger_pages = {entry.get("page") for entry in ledger_entries}
        if (
            source_ledger.get("generated") != expected_release_date
            or len(ledger_entries) != len(manifest_pages)
            or len(ledger_pages) != len(ledger_entries)
            or ledger_pages != manifest_pages
        ):
            failures.append(f"Release source ledger is not in exact parity with the {expected_release_date} publication manifest")
        for entry in source_ledger.get("entries", []):
            if entry.get("reviewed") != expected_release_date or not entry.get("official_sources"):
                failures.append("Release source ledger entry is missing its review date or official sources")
        stylesheet = (ROOT / "sitemap.xsl").read_text(encoding="utf-8")
        ET.fromstring(stylesheet)
        for marker in ("Big Bud Man XML Sitemap", "canonical URLs", "/discovery-status.json", "count(s:urlset/s:url)", "s:sitemapindex/s:sitemap", "XML sitemap index"):
            if marker not in stylesheet:
                failures.append(f"Sitemap stylesheet is missing marker: {marker}")
    except Exception as exc:
        failures.append(f"Invalid public discovery diagnostic: {exc}")
    for image in sorted((ROOT/"assets/images").glob("*.webp")):
        raw=image.read_bytes()
        if len(raw) < 16 or raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
            failures.append(f"Invalid WebP header: {image.relative_to(ROOT)}")
            continue
        declared=int.from_bytes(raw[4:8],"little")+8
        if declared != len(raw): failures.append(f"Truncated WebP: {image.relative_to(ROOT)} declares {declared} bytes, found {len(raw)}")
    if (ROOT/"CNAME").exists() and (ROOT/"CNAME").read_text().strip() != "bigbudman.com": failures.append("CNAME is not bigbudman.com")
    try:
        manifest=json.loads((ROOT/"site.webmanifest").read_text())
        if manifest.get("name") != "Big Bud Man": failures.append("Manifest name mismatch")
    except Exception as exc: failures.append(f"Invalid manifest: {exc}")
    try:
        pages = batch.get("pages", [])
        actual_urls = [item.get("url") for item in pages]
        # Releases normally carry three new pages. December 23 deliberately
        # uses one new authority page plus two material improvements because
        # another same-family article would duplicate recently served intent.
        supplemental = batch.get("supplemental_legal_bulletin")
        allowed_count = 4 if supplemental == "https://bigbudman.com/legal/federal-hemp-cannabinoid-ban-december-2026/" and actual_urls.count(supplemental) == 1 and batch.get("publication_date") == "2026-12-10" else 3
        dec23_balanced = batch.get("publication_date") == "2026-12-23" and len(pages) == 1 and len(batch.get("improved_pages", [])) == 2 and len(batch.get("improvements", [])) == 3
        portfolio = pages + batch.get("improved_pages", [])
        balanced = (
            batch.get("release_format") == "three-improvements"
            and 1 <= len(pages) <= len(portfolio) == 3
            and len({item.get("url") for item in portfolio}) == 3
            and len(batch.get("improvements", [])) == 3
            and {item.get("portfolio_label") for item in portfolio} == {"Data-led", "Authority-expansion", "Exploration"}
        )
        if batch.get("page_count") != len(pages) or (len(pages) != allowed_count and not dec23_balanced and not balanced):
            failures.append("Publication manifest must describe three new pages or a verified three-improvement portfolio")
        if batch.get("publication_date") == "2026-11-22" and len(pages) != 3:
            failures.append("November 22 publication manifest must describe exactly three new pages")
        if batch.get("publication_date") == "2026-11-23" and len(pages) != 3:
            failures.append("November 23 publication manifest must describe exactly three new pages")
        if batch.get("publication_date") == "2026-11-27" and len(pages) != 3:
            failures.append("November 27 publication manifest must describe exactly three improvements")
        if batch.get("publication_date") == "2026-11-29" and len(pages) != 3:
            failures.append("November 29 publication manifest must describe exactly three genuinely new pages")
        if batch.get("publication_date") == "2026-12-26" and len(pages) != 3:
            failures.append("December 26 publication manifest must describe exactly three genuinely new pages")
        if batch.get("publication_date") == "2026-12-27" and len(pages) != 3:
            failures.append("December 27 publication manifest must describe exactly three genuinely new pages")
        if batch.get("publication_date") == "2026-12-28":
            expected = {
                "https://bigbudman.com/legal/new-york-cannabis-expungement-records-guide/",
                "https://bigbudman.com/strains/avidekel-avi-1/",
                "https://bigbudman.com/gear/interconnected-smoke-alarm-replacement-guide/",
            }
            if len(pages) != 3 or set(actual_urls) != expected:
                failures.append("December 28 publication must include the exact legal, cultivar and gear pages")
        if batch.get("publication_date") == "2026-12-29":
            expected = {
                "https://bigbudman.com/guides/cannabis-trial-placebo-blinding-guide/",
                "https://bigbudman.com/strains/earlina-8-fc-grain-hemp/",
                "https://bigbudman.com/gear/cannabis-audio-braille-label-guide/",
            }
            if len(pages) != 3 or set(actual_urls) != expected:
                failures.append("December 29 publication must include the exact trials, cultivar and accessible-label pages")
        if batch.get("publication_date") == "2026-12-30":
            expected = {
                "https://bigbudman.com/guides/irradiated-cannabis-flower-label-guide/",
                "https://bigbudman.com/strains/ptc8510v-thcv/",
                "https://bigbudman.com/legal/massachusetts-cannabis-social-consumption-guide/",
            }
            if len(pages) != 3 or set(actual_urls) != expected:
                failures.append("December 30 publication must include the exact irradiation, THCV and licensing pages")
        if batch.get("publication_date") == "2026-12-31":
            expected = {
                "https://bigbudman.com/guides/rso-feco-cannabis-oil-label-guide/",
                "https://bigbudman.com/strains/siskiyou-gold-4-cbd-hemp/",
                "https://bigbudman.com/gear/cannabis-thermal-receipt-preservation-guide/",
            }
            if len(pages) != 3 or set(actual_urls) != expected:
                failures.append("December 31 publication must include the exact oil-label, CBD field-trial and receipt pages")
        if batch.get("publication_date") == "2027-01-01":
            expected = {
                "https://bigbudman.com/guides/why-cannabis-smells-skunky/",
                "https://bigbudman.com/strains/pink-kush/",
                "https://bigbudman.com/guides/dispensary-accessibility-before-you-go/",
            }
            if len(pages) != 3 or set(actual_urls) != expected or batch.get("release_format") != "three-new-pages":
                failures.append("January 1 publication must include the exact aroma, cultivar and accessibility pages")
        if len(actual_urls) != len(set(actual_urls)):
            failures.append("Publication manifest contains duplicate URLs")
        if any(item.get("portfolio_label") not in {"Data-led", "Authority-expansion", "Exploration"} for item in pages):
            failures.append("Publication manifest contains an invalid portfolio label")
        for rel_path in batch_paths:
            target = ROOT / rel_path
            if not target.exists():
                failures.append(f"Publication manifest target is missing: {rel_path}")
                continue
            markup = target.read_text(encoding="utf-8")
            published = re.search(r'<meta property="article:published_time" content="(\d{4}-\d{2}-\d{2})">', markup)
            if published:
                if (
                    published.group(1) != batch.get("publication_date")
                    and f'"dateModified":"{batch.get("publication_date")}"' not in markup
                ):
                    failures.append(f"Manifest target article is neither newly published nor materially updated in the active release: {rel_path}")
            elif f'"dateModified":"{batch.get("publication_date")}"' not in markup:
                failures.append(f"Manifest target technical surface review date does not match the active release: {rel_path}")
        if batch.get("monetization", {}).get("affiliate_links_added") != 0:
            failures.append("Publication manifest monetization count is not zero")
        if batch.get("image_qa", {}).get("editorial_placements") != 0 or batch.get("image_qa", {}).get("affiliate_or_product_images") != 0:
            failures.append("Publication manifest image-QA counts are incorrect")
    except Exception as exc: failures.append(f"Invalid publication manifest: {exc}")

    try:
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for stack_number, stack in enumerate(re.findall(r'<div class="story-stack">(.*?)</div>', home, re.S), start=1):
            destinations = re.findall(r'<a href="([^"]+)"', stack)
            duplicates = sorted(target for target, count in Counter(destinations).items() if count > 1)
            if duplicates:
                failures.append(f"Homepage story stack {stack_number} repeats destinations: {', '.join(duplicates)}")
        if 'data-value="concentrate"' not in home:
            failures.append("Homepage Clear-Lane Finder is missing the concentrate route")
        app = (ROOT / "assets/js/app.js").read_text(encoding="utf-8")
        canonical_host_markers = (
            "const canonicalHost = 'bigbudman.com'",
            "location.protocol !== 'https:'",
            "location.hostname !== canonicalHost",
            "location.pathname + location.search + location.hash",
            "location.replace('https://' + canonicalHost",
        )
        for bundle in sorted((ROOT / "assets/js").glob("app*.js")):
            bundle_text = bundle.read_text(encoding="utf-8")
            for marker in canonical_host_markers:
                if marker not in bundle_text:
                    failures.append(f"{bundle.relative_to(ROOT)}: missing canonical-host fallback marker {marker}")
        for marker in ("setGateIsolation", "node.inert = active", "trapAgeGateFocus", "event.key !== 'Tab'", "releaseAgeGate", "data-age-inert", "card.focus()"):
            if marker not in app: failures.append(f"Age-gate focus isolation is missing JavaScript marker: {marker}")
        for marker in ("ageDescription.id = 'age-description'", "ageCard.setAttribute('aria-describedby', ageDescription.id)"):
            if marker not in app: failures.append(f"Age-gate dialog description is missing JavaScript marker: {marker}")
        for marker in ("routes.concentrate", "cannabis-concentrates-dabs-label-safety-guide"):
            if marker not in app: failures.append(f"Homepage router is missing concentrate marker: {marker}")
        for marker in ('role="status" aria-live="polite"', 'role="group" aria-labelledby="quiz-question-1"', 'role="group" aria-labelledby="quiz-question-2" hidden', 'role="group" aria-labelledby="quiz-question-3" hidden', 'data-quiz-result aria-live="polite" hidden', 'app-20261129.js'):
            if marker not in home: failures.append(f"Homepage guide finder is missing accessible progression marker: {marker}")
        quiz_buttons = re.findall(r'<button\b[^>]+data-answer="[^"]+"[^>]*>', home)
        if not quiz_buttons or any('type="button"' not in button for button in quiz_buttons):
            failures.append("Homepage guide-finder answers are not explicit non-submit buttons")
        for marker in ("routes.concentrateContainer", "cannabis-concentrate-container-buying-guide", "currentStep.hidden = true", "nextStep.hidden = false", "result.hidden = false", "result.hidden = true", "firstStep.hidden = false", "$('h3', nextStep)?.focus()", "$('h3', result)?.focus()", "$('h3', firstStep)?.focus()"):
            if marker not in app: failures.append(f"Homepage guide-finder script is missing progression marker: {marker}")
        search_raw = (ROOT / "assets/js/search-index.js").read_text(encoding="utf-8")
        if '"url":"/guides/cannabis-concentrates-dabs-label-safety-guide/"' not in search_raw or 'shatter' not in search_raw:
            failures.append("Search index is missing the concentrate route or its shelf-language aliases")
        if 'data-value="beverage"' not in home:
            failures.append("Homepage Clear-Lane Finder is missing the beverage route")
        for marker in ("routes.beverage", "cannabis-beverages-label-timing-buying-guide"):
            if marker not in app: failures.append(f"Homepage router is missing beverage marker: {marker}")
        guide_hub = (ROOT / "guides/index.html").read_text(encoding="utf-8")
        for marker in ('data-guide-library', 'data-guide-search', 'data-guide-filter="format"', 'data-guide-card'):
            if marker not in guide_hub: failures.append(f"Guide library finder is missing marker: {marker}")
        collection_contracts = [
            ("guides/index.html", "guide-results", "data-guide-filter", "data-guide-search"),
            ("gear/index.html", "gear-results", "data-gear-filter", "data-gear-search"),
            ("strains/index.html", "strain-results", "data-filter|data-cannabinoid-filter", "data-strain-search"),
            ("legal/index.html", "state-results", "data-state-filter", "data-state-search"),
        ]
        for collection_path, result_id, button_pattern, search_marker in collection_contracts:
            collection_html = (ROOT / collection_path).read_text(encoding="utf-8")
            if f'id="{result_id}"' not in collection_html:
                failures.append(f"{collection_path} is missing the controlled result collection {result_id}")
            if not re.search(rf'<[^>]+{search_marker}[^>]+aria-controls="{result_id}"', collection_html):
                failures.append(f"{collection_path} search does not identify {result_id} as its result collection")
            filter_buttons = re.findall(rf'<button\b[^>]+(?:{button_pattern})[^>]*>', collection_html)
            if not filter_buttons:
                failures.append(f"{collection_path} has no auditable filter buttons")
            for button in filter_buttons:
                for required in ('type="button"', 'aria-pressed="', f'aria-controls="{result_id}"'):
                    if required not in button:
                        failures.append(f"{collection_path} filter button lacks {required}: {button[:140]}")
            if 'role="group"' not in collection_html:
                failures.append(f"{collection_path} filter controls are missing a named group")
            status_id = {
                "guides/index.html": "guide-result-status",
                "gear/index.html": "gear-result-status",
                "strains/index.html": "strain-result-status",
                "legal/index.html": "state-result-status",
            }[collection_path]
            groups = re.findall(r'<div\b[^>]+role="group"[^>]*>', collection_html)
            if not groups or not all(f'aria-describedby="{status_id}"' in group for group in groups):
                failures.append(f"{collection_path} filter groups do not describe their live result status {status_id}")
        if "setAttribute('aria-pressed', String(selected))" not in app:
            failures.append("Collection filters do not synchronize live aria-pressed state")
        if '"url":"/guides/cannabis-beverages-label-timing-buying-guide/"' not in search_raw or 'seltzer' not in search_raw:
            failures.append("Search index is missing the beverage route or its shelf-language aliases")
        if 'data-value="recall"' not in home:
            failures.append("Homepage Clear-Lane Finder is missing the recall route")
        for marker in ("routes.recall", "cannabis-product-recall-batch-checker"):
            if marker not in app: failures.append(f"Homepage router is missing recall marker: {marker}")
        if 'data-value="lab"' not in home:
            failures.append("Homepage Clear-Lane Finder is missing the lab-report route")
        for marker in ("routes.lab", "cannabis-certificate-of-analysis-coa-guide"):
            if marker not in app: failures.append(f"Homepage router is missing lab-report marker: {marker}")
        if 'data-value="urgent"' not in home:
            failures.append("Homepage Clear-Lane Finder is missing the urgent exposure route")
        for marker in ("routes.urgent", "cannabis-overconsumption-poisoning-response"):
            if marker not in app: failures.append(f"Homepage router is missing urgent-response marker: {marker}")
        source_directory = (ROOT / "guides/cannabis-official-source-directory/index.html").read_text(encoding="utf-8")
        for marker in ("poison.org", "findtreatment.gov", "fda.gov/safety/medwatch", "cpsc.gov/Recalls", "reportfraud.ftc.gov", "nhtsa.gov", "transportation.gov/odapc", "tsa.gov/travel/security-screening/whatcanibring/all-list", "usda.gov/topics/hemp", "cannabis.ny.gov/consumers", "Run the eight-part source test"):
            if marker not in source_directory: failures.append(f"Official-source directory is missing marker: {marker}")
        oral_comparison = (ROOT / "guides/cannabis-gummies-drinks-oils-capsules-comparison/index.html").read_text(encoding="utf-8")
        for marker in ("5 × 2 × 5 = 50 mg THC", "2 × 30 = 60 mg THC", "crosswalk-metrc-product-categories", "Compare three products without choosing for the reader", "No seller, brand, product, coupon, or affiliate link appears"):
            if marker not in oral_comparison: failures.append(f"Oral-format comparison is missing marker: {marker}")
        styles = (ROOT / "assets/css/styles.css").read_text(encoding="utf-8")
        if ".mobile-toc{display:block" not in styles or ".mobile-toc,.site-footer" not in styles:
            failures.append("Mobile section navigator lacks responsive or print behavior")
        for marker in ('.print-provenance{display:none}', '.print-provenance{display:block!important', '.official-links a[href^="http"]::after', 'attr(href)', '.prose thead{display:table-header-group}'):
            if marker not in styles:
                failures.append(f"Print/PDF citation integrity is missing stylesheet marker: {marker}")
        if "data-mobile-toc" not in app:
            failures.append("Article script does not synchronize mobile section navigation")
        discovery_checks = {
            "index.html": ("guides/cannabis-next-day-impairment-evidence-guide/", "guides/cbn-products-label-evidence-guide/", "legal/cannabis-federal-property-rules-guide/", "legal/marijuana-rescheduling-status-november-2026/", "guides/cannabis-social-hosting-guest-safety-plan/", "guides/terpenes/", "gear/cannabis-loupe-pocket-microscope-guide/", "guides/cannabis-cbd-chronic-pain-evidence-guide/", "guides/storage/", "gear/cannabis-accessibility-tools-buying-guide/", "guides/cannabis-strain-cultivar-chemotype-chemovar-lot-guide/", "strains/baox-hemp/", "gear/cannabis-product-photo-documentation-kit-buying-guide/", "guides/cannabis-tools-calculators-checklists-hub/"),
            "strains/index.html": ("stem-cell-cbg/", "panakeia-beta-hurv19pan/", "cherry-blonde-cbd/", "cherry-blossom-cbd-hemp/", "maverick-cbd-hemp/", "crs-1-grain-hemp/", "falkowski-cbd-mix-hemp/", "tcb-s1-cbd-hemp/", "berry-blossom-cbd-hemp/", "dutch-delight-cbd-hemp/", "abacus-cbd-hemp/", "hash-plant/", "henola-hemp/", "baox-hemp/", "arkryder-hemp/", "tjs-cbd-hemp/", "nbs-cbd-1-hemp/", "santiam-hemp/", "bialobrzeskie-hemp/", "finola-industrial-hemp/", "futura-75-industrial-hemp/", "carmagnola-industrial-hemp/", "anka-industrial-hemp/", f"{expected_strain_cards} STRAIN FIELD NOTES", "NO VERIFIED CULTIVAR IMAGE", 'data-cannabinoid-filter="hemp"', 'data-cannabinoid-filter="industrial"'),
            "guides/index.html": ("cannabis-lab-report-detection-quantitation-limits-guide/", "cannabis-memory-attention-cognition-evidence-guide/", "indica-sativa-hybrid-label-evidence-guide/", "cannabis-fertility-preconception-evidence-guide/", "cannabis-product-dates-condition-decision-guide/", "cannabis-shared-kitchen-edible-safety-plan/", "new-york-cannabis-seed-clone-buying-guide/", "cannabis-home-fire-safety-plan/", "cannabis-nicotine-tobacco-co-use-guide/", "cannabis-allergy-symptom-exposure-guide/", "cannabis-next-day-impairment-evidence-guide/", "cannabis-cbd-chronic-pain-evidence-guide/", "cannabis-cbd-cancer-claims-evidence-guide/", "cannabis-menu-package-receipt-match-checklist/", "cannabis-exercise-workout-heat-safety/", "new-york-home-cannabis-pest-mold-ipm-guide/", "new-york-home-cannabis-harvest-drying-curing-log/", "cannabis-cbd-epilepsy-seizure-care-guide/", "cannabis-glaucoma-eye-pressure-vision-guide/", "cbd-patches-transdermal-label-evidence-guide/", "cannabis-package-seal-tamper-evidence-checklist/", "cannabis-dry-mouth-dental-oral-health-guide/", "cannabis-edible-label-math-checker/", "cbg-products-label-evidence-guide/", "cannabis-contaminant-test-results-guide/", "cannabis-child-resistant-packaging-home-storage-guide/", "cannabis-official-source-directory/", "cannabis-gummies-drinks-oils-capsules-comparison/", "cannabis-claim-fact-check-worksheet/", "Store cannabis safely by product type", "Thirty useful paths", "Comparing packaged cannabis flower", 'data-guide-sort', 'data-updated="2026-11-05"', 'data-guide-filter="health"', 'data-guide-filter="workplace"'),
            "gear/index.html": ("home-grow-circulation-fan-airflow-buying-guide/", "home-grow-tent-room-fit-buying-guide/", "cannabis-replacement-parts-compatibility-guide/", "home-grow-plant-support-trellis-buying-guide/", "cbd-oil-dropper-replacement-bottle-fit-guide/", "cannabis-product-photo-documentation-kit-buying-guide/", "cannabis-drying-rack-buying-guide/", "cannabis-liquid-measuring-tool-buying-guide/", "cannabis-label-magnifier-task-light-buying-guide/", "cannabis-harvest-trimming-scissors-buying-guide/", "home-grow-timer-controller-buying-guide/", "cannabis-rolling-machine-buying-guide/", "home-grow-ph-ec-meter-buying-guide/", "home-grow-temperature-humidity-monitor-buying-guide/", "cannabis-home-testing-kit-buying-guide/", "used-cannabis-accessory-buying-safety-guide/", "cannabis-accessibility-tools-buying-guide/", "smell-proof-storage/", "cannabis-rolling-tray-buying-guide/", "cannabis-rolling-paper-cone-guide/", "digital-scale-buying-calibration-guide/", "cannabis-tool-cleaning-kit/", "indoor-cannabis-grow-light-buying-cost-planner/", "cannabis-gear-comparison-worksheet/", "cannabis-accessory-return-warranty-recall-guide/", "dry-herb-vaporizer-dosing-capsule-guide/", "home-grow-soil-coco-hydro-media-comparison/", "Choose a home testing system", "All 50", "2026-11-30"),
            "guides/read-a-label/index.html": ("Build a date chain", "Preserve a label-to-lot evidence card", "cannabis.ny.gov/part-128-guidance", "cannabis-certificate-of-analysis-coa-guide/", "cannabis-product-recall-batch-checker/"),
            "responsible-use/index.html": ("guides/cannabis-exercise-workout-heat-safety/",),
            "guides/cannabis-exercise-workout-heat-safety/index.html": ("cdc.gov/cannabis/health-effects/brain-health", "cdc.gov/heat-health/risk-factors/heat-and-athletes", "nhtsa.gov/risky-driving/drug-impaired-driving", "2026list_en_final_clean"),
            "gear/cannabis-rolling-paper-cone-guide/index.html": ("data-paper-comparison", "Cost per usable item", "No commercial link appears"),
            "gear/cannabis-pre-roll-tube-case-buying-guide/index.html": ("Turn fit into an auditable record", "Compare three exact candidates before price", "Inspect the delivered item before contact", "No model was purchased, handled, measured, cleaned, filled, tested, ranked, or endorsed"),
            "guides/cannabis-nicotine-tobacco-co-use-guide/index.html": ("Build a two-product clock", "1-800-QUIT-NOW", "NO SAFE-RATIO MATH", "cdc.gov/cannabis/faq/", "smokefree.gov/tools-tips/quit-methods"),
            "gear/cannabis-ashtray-ember-disposal-guide/index.html": ("cannabis-lighter-flame-safety-guide/",),
            "guides/cannabis-cbd-medication-interactions/index.html": ("cannabis-cbd-chronic-pain-evidence-guide/", "cannabis-cbd-cancer-claims-evidence-guide/"),
            "guides/cannabis-before-surgery-anesthesia/index.html": ("cannabis-cbd-cancer-claims-evidence-guide/",),
            "guides/cbg-products-label-evidence-guide/index.html": ("stem-cell-cbg/",),
            "guides/storage/index.html": ("smell-proof-storage/", "Use five controls instead of one container", "No home method can certify"),
            "gear/cannabis-accessibility-tools-buying-guide/index.html": ("cannabis-gear-comparison-worksheet/", "exact blocked task", "No merchant or product link appears"),
            "guides/new-york-home-cannabis-grow-planner/index.html": ("new-york-home-cannabis-pest-mold-ipm-guide/", "new-york-home-cannabis-harvest-drying-curing-log/", "indoor-cannabis-grow-light-buying-cost-planner/"),
            "guides/new-york-home-cannabis-pest-mold-ipm-guide/index.html": ("new-york-home-cannabis-harvest-drying-curing-log/",),
            "guides/new-york-home-cannabis-harvest-drying-curing-log/index.html": ("Mass remaining (%)", "extension.oregonstate.edu", "blog.uvm.edu", "Do not smoke or ingest a sample"),
            "guides/cannabis-next-day-impairment-evidence-guide/index.html": ("Read the systematic review in both directions", "pubmed.ncbi.nlm.nih.gov/36475998", "self-checks cannot certify performance", "intentionally gives no waiting period"),
            "gear/indoor-cannabis-grow-light-buying-cost-planner/index.html": ("new-york-home-cannabis-pest-mold-ipm-guide/",),
            "guides/cannabis-contaminant-test-results-guide/index.html": ("new-york-home-cannabis-pest-mold-ipm-guide/",),
            "gear/cannabis-inventory-label-record-kit/index.html": ("digital-scale-buying-calibration-guide/",),
            "guides/full-spectrum-broad-spectrum-cbd-isolate/index.html": ("cbd-drinks-powders-label-buying-guide/", "cbd-hemp-flower-label-legal-guide/", "cannabis-drug-testing-thc-results-guide/"),
            "guides/cbd-oil-tincture-label-buying-guide/index.html": ("cannabis-cbd-epilepsy-seizure-care-guide/",),
            "guides/cannabis-101/index.html": ("delta-8-thc-label-safety-guide/",),
            "guides/flower/index.html": ("cannabis-flower-freshness-package-date-buying-guide/",),
            "legal/shop-legal/index.html": ("cannabis-menu-package-receipt-match-checklist/", "new-york-cannabis-delivery-online-order-verification-guide/"),
            "guides/cannabis-product-price-label-comparison-calculator/index.html": ("data-compare-tax", "data-compare-fees", "data-compare-total", "Pass the comparison gate", "valid result is no purchase", "cannabis-product-dates-condition-decision-guide/", "app-20261129.js"),
            "guides/cbd-gummies-label-buying-guide/index.html": ("cannabis-edible-allergen-ingredient-label-guide/",),
            "guides/cannabis-product-complaint-adverse-event-reporting/index.html": ("cannabis-accessory-return-warranty-recall-guide/", "cannabis-menu-package-receipt-match-checklist/", "cannabis-edible-allergen-ingredient-label-guide/"),
            "guides/terpenes/index.html": ("1%", "10 mg/g", "pubmed.ncbi.nlm.nih.gov/40603590", "25-term descriptive vocabulary"),
            "gear/cannabis-loupe-pocket-microscope-guide/index.html": ("data-loupe-comparison", "data-loupe-fov-result", "$15.33", "Blank fields stay unknown"),
            "guides/cbn-products-label-evidence-guide/index.html": ("modified intention-to-treat", "pubmed.ncbi.nlm.nih.gov/37796540", "No product, brand, seller, coupon or affiliate link appears"),
            "legal/cannabis-federal-property-rules-guide/index.html": ("April 28, 2026", "36 CFR 2.35", "federalregister.gov/documents/2026/04/28/2026-08176"),
            "guides/cannabis-social-hosting-guest-safety-plan/index.html": ("1-800-222-1222", "original labeled package", "No cannabis seller, delivery service, party kit, product, coupon or affiliate link appears"),
            "gear/cannabis-lighter-flame-safety-guide/index.html": ("Compare three exact models before checkout", "U.S. CPSC: Recalls and Product Safety Warnings", "No merchant, product, price, coupon, ranking, or affiliate link appears"),
            "gear/used-cannabis-accessory-buying-safety-guide/index.html": ("Adjusted used cost", "cpsc.gov/Business--Manufacturing/Online-Sellers-Safety-Guide", "used-lithium-ion-batteries", "No marketplace, merchant, product, model, price, coupon, or affiliate link appears"),
            "guides/cannabis-home-fire-safety-plan/index.html": ("Map the home by ignition path", "Build the alarm and escape layer first", "usfa.fema.gov/prevention/home-fires/at-risk-audiences/smoking/", "cannabis.ny.gov/system/files/documents/2024/07/homecultivationoverview.pdf"),
            "gear/home-grow-ph-ec-meter-buying-guide/index.html": ("Buy the measurement.", "Compare three exact systems", "nist.gov/programs-projects/ph-metrology", "usgs.gov/publications/chapter-a63"),
            "guides/new-york-cannabis-seed-clone-buying-guide/index.html": ("Buy a traceable start.", "Compare three exact candidates", "home-cultivation-faqs", "9-NYCRR-115.4", "No seller, seed, plant, cultivar, price, rating, coupon, availability claim, or affiliate link appears"),
            "gear/cannabis-rolling-machine-buying-guide/index.html": ("Build one compatibility card", "Compare three exact systems before price", "annualized device cost", "Use the return window before product contact", "consumer.ftc.gov/articles/warranties"),
            "guides/cannabis-shared-kitchen-edible-safety-plan/index.html": ("Start with the no-shared-kitchen gate", "Keep four records from collapsing into one", "Use one edible handoff record", "health.ny.gov/community/cannabis/safety.htm", "fda.gov/food/retail-food-protection/allergen-removal"),
            "gear/home-grow-timer-controller-buying-guide/index.html": ("Build the exact load-and-control record", "Compare three exact systems before price", "Use the return window", "Write the failure-state card", "CCCEI-Brand-Power-Strips-Recalled", "No affiliate or merchant link appears"),
            "guides/cannabis-product-dates-condition-decision-guide/index.html": ("Use the condition and recall gate", "Name the date before interpreting it", "Build the five-record identity", "Use the format-specific condition matrix", "cannabis.ny.gov/part-128-guidance", "cpsc.gov/Recalls/2026/Arizer-Solo-III"),
            "guides/cannabis-fertility-preconception-evidence-guide/index.html": ("Do not collapse six endpoints", "Read a fertility study in both directions", "Build one preconception exposure record", "Reject the universal countdown", "asrm.org/practice-guidance", "cdc.gov/reproductive-health/infertility-faq"),
            "gear/cannabis-harvest-trimming-scissors-buying-guide/index.html": ("Separate the four cutting jobs", "Build the hand-and-task fit card", "Compare three exact tools before price", "Use the return window before plant contact", "extension.umn.edu", "No scissor, shear, snip"),
            "guides/indica-sativa-hybrid-label-evidence-guide/index.html": ("The short answer is useful but narrow", "Separate five things", "2026 systematic review", "Build the product record", "six-gate shopping comparison", "s42238-026-00528-3", "journal.pone.0267498"),
            "gear/cannabis-label-magnifier-task-light-buying-guide/index.html": ("Translate the barrier into a reading task", "Compare tool types", "Measure the task", "Put three exact systems", "Use the return window", "nei.nih.gov/eye-health-information/vision-rehabilitation", "No magnifier, light, phone app"),
            "guides/cannabis-memory-attention-cognition-evidence-guide/index.html": ("Start by naming the cognitive job", "Keep three evidence windows separate", "Build one product, time, function, and task record", "CDC: Cannabis and Brain Health", "1-800-222-1222"),
            "gear/cannabis-liquid-measuring-tool-buying-guide/index.html": ("Start with the label, not the tool aisle", "Compare four measuring systems", "Keep volume and ingredient amount in separate columns", "Use the return window before product contact", "FDA Safe Use Initiative"),
            "editorial-policy/index.html": ("Sitemap date integrity", "legacy Search Console compatibility endpoint", "cannot be later than the current publication batch", "Forced-color interface integrity", "Checked-in source entry-point integrity", "Checked-in publication parity", "Documented publication-inventory parity", "Deployed discovery-response integrity", "Search-result review-date parity", "Visible publication-history parity"),
            "updates/index.html": ("guides/cannabis-memory-attention-cognition-evidence-guide/", "gear/cannabis-liquid-measuring-tool-buying-guide/", "editorial-policy/", "November 5, 2026"),
            "site-index/index.html": ("guides/cannabis-memory-attention-cognition-evidence-guide/", "gear/cannabis-liquid-measuring-tool-buying-guide/", "editorial-policy/", "November 5, 2026", "updates/"),
        }
        discovery_checks["guides/index.html"] = tuple(
            'data-updated="2026-12-10"' if marker == 'data-updated="2026-11-05"' else marker
            for marker in discovery_checks["guides/index.html"]
        ) + ("cannabis-blood-donation-eligibility-guide/", "cannabis-migraine-headache-evidence-guide/", "cannabis-caregiving-sober-adult-handoff-plan/", "cannabis-moving-day-relocation-checklist/", "cannabis-diabetes-blood-sugar-dka-safety/", "cannabis-ptsd-evidence-safety-guide/", "cannabis-sleep-apnea-osa-evidence-safety-guide/", "cannabis-qr-code-coa-verification-safety-guide/")
        discovery_checks["gear/index.html"] = tuple(
            "All 42" if marker == "All 32" else "2026-11-16" if marker == "2026-11-05" else marker
            for marker in discovery_checks["gear/index.html"]
        ) + ("cannabis-smoke-air-quality-monitor-buying-guide/", "home-grow-ventilation-fan-buying-guide/", "cannabis-lockbox-buying-guide/", "home-grow-watering-tools-buying-guide/", "cannabis-concentrate-container-buying-guide/", "cannabis-device-charger-cable-buying-guide/", "home-grow-dehumidifier-buying-guide/", "cannabis-infusion-appliance-buying-guide/", "dry-herb-vaporizer-dosing-capsule-guide/")
        discovery_checks["guides/cannabis-blood-donation-eligibility-guide/index.html"] = (
            "Keep five screening lanes separate",
            "redcrossblood.org/local-homepage/news/article/can-you-donate-blood-if-you-use-cannabis-.html",
            "Synthetic cannabinoid",
            "No blood, donor, product, medicine",
        )
        discovery_checks["gear/cannabis-smoke-air-quality-monitor-buying-guide/index.html"] = (
            "Compare three exact monitors before price",
            "epa.gov/indoor-air-quality-iaq/low-cost-air-pollution-monitors",
            "SMOKE ALARMS ARE LIFE-SAFETY DEVICES",
            "No monitor, sensor, alarm, purifier",
        )
        discovery_checks["guides/cannabis-migraine-headache-evidence-guide/index.html"] = (
            "Keep result, boundary, and unanswered question together",
            "pubmed.ncbi.nlm.nih.gov/41469488",
            "CBD-dominant flower did not beat placebo",
            "No person, headache, medicine, cannabis product",
        )
        discovery_checks["gear/home-grow-ventilation-fan-buying-guide/index.html"] = (
            "Compare performance where the system operates",
            "Require exact motor-and-controller compatibility",
            "cpsc.gov/s3fs-public/finalreport.pdf",
            "No fan, duct, filter, room, plant",
        )
        discovery_checks["guides/cannabis-caregiving-sober-adult-handoff-plan/index.html"] = (
            "Use a closed-loop sober-adult handoff",
            "Do not use a clearance countdown",
            "1-800-222-1222",
            "cdc.gov/cannabis/health-effects/driving.html",
            "Household planning for adults 21+",
        )
        discovery_checks["gear/cannabis-lockbox-buying-guide/index.html"] = (
            "Buy access control.",
            "Measure the loaded interior",
            "Run an acceptance test before the return deadline",
            "cpsc.gov/FAQ/Special-Packaging-PPPA-FAQs",
            "No lockbox, safe, bag, lock, merchant",
        )
        discovery_checks["guides/cannabis-moving-day-relocation-checklist/index.html"] = (
            "Classify the move before touching inventory",
            "Use the state-line stop gate",
            "pe.usps.com/text/pub52/pub52c4_020.htm",
            "Relocation-planning education for adults 21+",
        )
        discovery_checks["gear/home-grow-watering-tools-buying-guide/index.html"] = (
            "Draw the complete water path",
            "Run a plain-water acceptance test",
            "cpsc.gov/FAQ/Extension-Cords",
            "No tool, pump, vessel, tubing, liquid, plant",
        )
        discovery_checks["guides/cannabis-diabetes-blood-sugar-dka-safety/index.html"] = (
            "Start with the evidence boundary",
            "Do not diagnose by appearance",
            "diabetesjournals.org/care/article/49/Supplement_1/S89/163932",
            "not diagnosis, individualized medical advice",
        )
        discovery_checks["gear/cannabis-concentrate-container-buying-guide/index.html"] = (
            "Define the container job before shopping",
            "Run an empty return-window test",
            "cannabis.ny.gov/part-128-guidance",
            "No container, liner, tool, concentrate",
        )
        discovery_checks["guides/cannabis-ptsd-evidence-safety-guide/index.html"] = (
            "Keep six different claims in six different boxes",
            "Separate immediate change from long-term function",
            "ptsd.va.gov/professional/treat/cooccurring/marijuana_ptsd_vets.asp",
            "healthquality.va.gov/guidelines/MH/ptsd/",
            "not diagnosis, a PTSD assessment",
        )
        discovery_checks["gear/cannabis-device-charger-cable-buying-guide/index.html"] = (
            "Match the whole charging system",
            "Treat connector shape as one field",
            "fda.gov/tobacco-products/tobacco-products-ingredients-components/tips-help-avoid-vape-battery-fires-or-explosions",
            "epa.gov/recycle/frequent-questions-lithium-ion-batteries",
            "No charger, cable, battery, vaporizer",
        )
        discovery_checks["guides/cannabis-seed-storage-record-guide/index.html"] = (
            "Pass the legal and identity gate first",
            "Build one storage system, not a pile of products",
            "Use a receipt-to-planting record",
            "extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/saving-vegetable-seeds",
            "No source cited here authenticates a cannabis cultivar",
        )
        discovery_checks["gear/index.html"] += (
            "Four gates between a shortlist and a purchase",
            "Active affiliate links: none",
        )
        discovery_checks["editorial-policy/index.html"] += ("Semantic table-header integrity", "Brand-image loading integrity", "Mobile-navigation state integrity", "Site-search dialog naming integrity", "Guide-finder progression integrity", "Fresh static discovery path", "Collection-control outcome relationship", "QR destination and product-evidence boundary")
        discovery_checks["updates/index.html"] = (
            "guides/cannabis-ptsd-evidence-safety-guide/",
            "gear/cannabis-device-charger-cable-buying-guide/",
            "editorial-policy/",
            "November 11, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "guides/cannabis-ptsd-evidence-safety-guide/",
            "gear/cannabis-device-charger-cable-buying-guide/",
            "editorial-policy/",
            "November 11, 2026",
            "updates/",
            "data-site-index-filter",
            "data-site-index-item",
            "app-20261129.js",
        )
        discovery_checks["index.html"] += (
            "guides/first-cannabis-dispensary-visit-checklist/",
            "guides/cannabis-power-outage-evacuation-safety-plan/",
            "strains/bialobrzeskie-hemp/",
        )
        discovery_checks["guides/index.html"] += (
            "first-cannabis-dispensary-visit-checklist/",
            "cannabis-power-outage-evacuation-safety-plan/",
            'data-updated="2026-11-22"',
        )
        discovery_checks["gear/index.html"] = tuple(
            "All 46" if marker == "All 45" else "2026-11-21" if marker == "2026-11-19" else marker
            for marker in discovery_checks["gear/index.html"]
        ) + ("cannabis-rosin-press-buying-safety-guide/",)
        discovery_checks["guides/first-cannabis-dispensary-visit-checklist/index.html"] = (
            "Build the five-minute pre-visit card",
            "Run the package handoff before paying",
            "cannabis.ny.gov/consumers",
            "cannabis.ca.gov/consumers/whats-legal",
            "not legal, medical, financial, dosing, driving, travel, or product advice",
        )
        discovery_checks["guides/cannabis-power-outage-evacuation-safety-plan/index.html"] = (
            "Use the life-safety gate first",
            "Quarantine first; decide later",
            "1-800-222-1222",
            "epa.gov/recycle/frequent-questions-lithium-ion-batteries",
            "Do not delay evacuation",
        )
        discovery_checks["strains/index.html"] += (
            "the-wife-cbd-hemp/",
            "bialobrzeskie-hemp/",
            '"dateModified":"2026-11-30"',
        )
        discovery_checks["strains/the-wife-cbd-hemp/index.html"] = (
            "Keep the two 2021 comparisons separate",
            "Read the Utah numbers at their actual size",
            "extension.usu.edu/crops/research/outdoor-floral-hemp-research-in-utah",
            "10.1002/agg2.70125",
            "No verified cultivar photograph",
        )
        discovery_checks["strains/bialobrzeskie-hemp/index.html"] = (
            "Read three trials as three bounded answers",
            "Latitude changes the question before the seed is opened",
            "hemp.ucdavis.edu/news/2025-multi-state-hemp-variety-trial",
            "content.ces.ncsu.edu/fiber-hemp-variety-trial-results-2023-2024",
            "No verified cultivar photograph",
        )
        discovery_checks["editorial-policy/index.html"] += (
            "Emergency-readiness and first-visit boundaries",
            "Live legacy-sitemap parity",
            "Water-activity and retail-form boundaries",
            "Cultivar and site-year research boundaries",
            "Canonical-host fallback",
            "Fast-acting edible claim boundaries",
            "Home-grow system comparison boundaries",
            "Tool and calculator boundaries",
            "Kidney-health evidence boundaries",
            "Heated concentrate hardware boundaries",
            "Rental-housing documentation boundaries",
            "Policy reviewed November 30, 2026",
        )
        discovery_checks["updates/index.html"] = (
            "guides/cannabis-cbd-kidney-health-safety-guide/",
            "gear/cannabis-erig-enail-buying-safety-guide/",
            "guides/cannabis-rental-housing-lease-smoke-documentation-guide/",
            "editorial-policy/",
            "November 25, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "guides/cannabis-cbd-kidney-health-safety-guide/",
            "gear/cannabis-erig-enail-buying-safety-guide/",
            "guides/cannabis-rental-housing-lease-smoke-documentation-guide/",
            "editorial-policy/",
            "November 25, 2026",
            "updates/",
            "data-site-index-filter",
            "data-site-index-item",
            "app-20261129.js",
        )
        discovery_checks["index.html"] += (
            "guides/cannabis-cbd-kidney-health-safety-guide/",
            "gear/cannabis-erig-enail-buying-safety-guide/",
            "guides/cannabis-rental-housing-lease-smoke-documentation-guide/",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-cbd-kidney-health-safety-guide/",
            "cannabis-rental-housing-lease-smoke-documentation-guide/",
            'data-updated="2026-11-25"',
        )
        discovery_checks["gear/index.html"] += ("cannabis-erig-enail-buying-safety-guide/",)
        discovery_checks["guides/cannabis-cbd-kidney-health-safety-guide/index.html"] = (
            "Separate five kidney questions",
            "pubmed.ncbi.nlm.nih.gov/40225360",
            "FDA Tacrolimus Label",
            "not diagnosis, treatment, transplant eligibility advice",
        )
        discovery_checks["gear/cannabis-erig-enail-buying-safety-guide/index.html"] = (
            "Buy the complete heat system",
            "Compare three exact systems before price",
            "Use the return window before concentrate contact",
            "No merchant, brand, model, price, coupon, rating, stock claim, or affiliate link appears",
        )
        discovery_checks["guides/cannabis-rental-housing-lease-smoke-documentation-guide/index.html"] = (
            "Classify the housing before reading one rule",
            "Run a clause-by-clause lease audit",
            "epa.gov/indoor-air-quality-iaq/secondhand-marijuana-smoke-and-indoor-air-quality",
            "not legal advice, an interpretation of a lease",
        )
        discovery_checks["editorial-policy/index.html"] += (
            "Menopause evidence boundaries",
            "Vape end-of-life and conversion boundaries",
            "Daily discovery integration integrity",
            "Policy reviewed November 30, 2026",
        )
        discovery_checks["updates/index.html"] = (
            "guides/cannabis-menopause-symptoms-evidence-safety-guide/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
            "editorial-policy/",
            "November 26, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "guides/cannabis-menopause-symptoms-evidence-safety-guide/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
            "editorial-policy/",
            "November 26, 2026",
            "updates/",
            "data-site-index-filter",
            "data-site-index-item",
            "app-20261129.js",
        )
        discovery_checks["index.html"] += (
            "guides/cannabis-menopause-symptoms-evidence-safety-guide/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-menopause-symptoms-evidence-safety-guide/",
            'data-updated="2026-11-26"',
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-vape-battery-cartridge-disposal-guide/",
            "Route every vape component",
            "2026-11-30",
        )
        discovery_checks["guides/cannabis-menopause-symptoms-evidence-safety-guide/index.html"] = (
            "Run the eight-part evidence-transfer screen",
            "pubmed.ncbi.nlm.nih.gov/33759668",
            "The Menopause Society: Hot Flashes",
            "not diagnosis, a menopause treatment plan",
            "No cannabis product, menopause supplement, clinic, brand, seller, coupon, rating, or affiliate link appears",
        )
        discovery_checks["gear/cannabis-vape-battery-cartridge-disposal-guide/index.html"] = (
            "Use the format-specific disposal matrix",
            "Verify the destination and keep a disposal receipt",
            "Put end-of-life proof on the checkout screen",
            "Active affiliate links: none",
            "Sources reviewed November 29, 2026",
        )
        discovery_checks["editorial-policy/index.html"] += (
            "Mood-disorder evidence and crisis boundaries",
            "Home-grow enclosure and commercial boundaries",
            "Policy reviewed November 30, 2026",
        )
        discovery_checks["updates/index.html"] = (
            "guides/cannabis-depression-bipolar-mood-evidence-safety-guide/",
            "gear/home-grow-tent-room-fit-buying-guide/",
            "editorial-policy/",
            "November 27, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "guides/cannabis-depression-bipolar-mood-evidence-safety-guide/",
            "gear/home-grow-tent-room-fit-buying-guide/",
            "editorial-policy/",
            "November 27, 2026",
            "updates/",
            "data-site-index-filter",
            "data-site-index-item",
            "app-20261129.js",
        )
        discovery_checks["index.html"] += (
            "guides/cannabis-depression-bipolar-mood-evidence-safety-guide/",
            "gear/home-grow-tent-room-fit-buying-guide/",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-depression-bipolar-mood-evidence-safety-guide/",
            'data-updated="2026-11-29"',
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-tent-room-fit-buying-guide/",
            "Choose a home-grow tent system",
            "2026-11-30",
        )
        discovery_checks["guides/cannabis-depression-bipolar-mood-evidence-safety-guide/index.html"] = (
            "Read the current evidence at its actual strength",
            "Put the safety route before the evidence debate",
            "pubmed.ncbi.nlm.nih.gov/41856154",
            "NIMH: Bipolar Disorder",
            "No cannabis product, CBD brand, clinic, supplement, mental-health app, seller, coupon, rating, or affiliate link appears",
        )
        discovery_checks["gear/home-grow-tent-room-fit-buying-guide/index.html"] = (
            "Measure the service envelope—not the catalog footprint",
            "Build the frame and hanging-load map",
            "Run a product-free dry acceptance test",
            "No merchant, model, live price, stock, discount, rating, product image, or affiliate link appears",
            "Sources reviewed November 27, 2026",
        )
        discovery_checks["index.html"] += (
            "guides/home-grow-between-cycle-sanitation-reset-checklist/",
            "guides/cannabis-tinnitus-hearing-evidence-safety-guide/",
            "strains/maverick-cbd-hemp/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
        )
        discovery_checks["guides/index.html"] += (
            "home-grow-between-cycle-sanitation-reset-checklist/",
            "cannabis-tinnitus-hearing-evidence-safety-guide/",
            'data-updated="2026-11-29"',
        )
        discovery_checks["strains/index.html"] += (
            "maverick-cbd-hemp/",
            '"dateModified":"2026-11-30"',
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-vape-battery-cartridge-disposal-guide/",
            "Route every vape component",
            "2026-11-30",
        )
        discovery_checks["guides/home-grow-between-cycle-sanitation-reset-checklist/index.html"] = (
            "Preserve the evidence before the room changes",
            "Run the reset in one direction",
            "Keep cleaning, sanitizing and pest control in separate lanes",
            "extension.umn.edu/garden-and-home/yard-and-garden",
            "ipm.cahnr.uconn.edu",
            "epa.gov/pesticide-registration/selected-epa-registered-disinfectants",
        )
        discovery_checks["guides/cannabis-tinnitus-hearing-evidence-safety-guide/index.html"] = (
            "Use the hearing-care gate before the cannabis question",
            "Read each evidence lane at its actual strength",
            "pubmed.ncbi.nlm.nih.gov/33364406",
            "nidcd.nih.gov/health/sudden-deafness",
            "No cannabis product, CBD brand, hearing device, supplement, clinic, seller, rating, coupon or affiliate link appears",
        )
        discovery_checks["strains/maverick-cbd-hemp/index.html"] = (
            "Keep the four Maverick evidence objects separate",
            "Read the 2020 numbers as site-year results",
            "2020%20CBD%20Hemp%20Report.pdf",
            "2020-UW-Madison-Wisconsin-Hemp-Cultivar-Trial.pdf",
            "No verified cultivar photograph",
        )
        discovery_checks["gear/cannabis-vape-battery-cartridge-disposal-guide/index.html"] = (
            "Use the intact-device decision tree",
            "Compare three exact systems by lifecycle",
            "frequent-questions-lithium-ion-batteries",
            "Active affiliate links: none",
            "Sources reviewed November 29, 2026",
        )
        discovery_checks["editorial-policy/index.html"] += (
            "Between-cycle cultivation sanitation",
            "Tinnitus, hearing and association boundaries",
            "Multi-site hemp trial boundaries",
            "Versioned interactive assets",
            "Policy reviewed November 30, 2026",
        )
        discovery_checks["updates/index.html"] = (
            "guides/home-grow-between-cycle-sanitation-reset-checklist/",
            "guides/cannabis-tinnitus-hearing-evidence-safety-guide/",
            "strains/maverick-cbd-hemp/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
            "editorial-policy/",
            "November 29, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "guides/home-grow-between-cycle-sanitation-reset-checklist/",
            "guides/cannabis-tinnitus-hearing-evidence-safety-guide/",
            "strains/maverick-cbd-hemp/",
            "gear/cannabis-vape-battery-cartridge-disposal-guide/",
            "editorial-policy/",
            "November 29, 2026",
            "updates/",
            "data-site-index-filter",
            "data-site-index-item",
            "app-20261129.js",
        )
        discovery_checks["index.html"] += (
            "guides/cannabis-coa-retest-amended-report-comparison/",
            "gear/cannabis-infusion-kitchen-thermometer-buying-guide/",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-coa-retest-amended-report-comparison/",
            'data-updated="2026-11-30"',
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-infusion-kitchen-thermometer-buying-guide/",
            "Choose an infusion kitchen thermometer",
            "All 50",
            "2026-11-30",
        )
        discovery_checks["guides/cannabis-coa-retest-amended-report-comparison/index.html"] = (
            "Name the event before comparing the number",
            "Freeze each evidence object before the link changes",
            "California DCC: Testing Laboratories",
            "New York OCM: Sampling Firm and Laboratory Testing Q&amp;A",
            "A later passing report does not by itself prove",
        )
        discovery_checks["gear/cannabis-infusion-kitchen-thermometer-buying-guide/index.html"] = (
            "Match the thermometer to the actual measurement job",
            "Compare three exact tools before checkout",
            "NIST: Temperature Traceability and Accuracy",
            "USDA FSIS: How to Use a Food Thermometer",
            "No merchant, model, price, stock, rating, discount, product image, testing claim or affiliate link appears",
        )
        discovery_checks["strains/crs-1-grain-hemp/index.html"] = (
            "Do not collapse the approved list into the field trial",
            "Read the 2020 result as a site-year—not a score",
            "Michigan State University: 2020 Grain &amp; Fiber Hemp Variety Trial",
            "Health Canada: 2026 List of Approved Cultivars",
            "No seed seller, crop input, equipment, price, availability, rating, performance claim, product image, or affiliate link is recommended",
        )
        discovery_checks["editorial-policy/index.html"] += (
            "CoA revision, retest and remediation boundaries",
            "Kitchen temperature-measurement boundaries",
            "Public discovery-diagnostic boundary",
            "Policy reviewed November 30, 2026",
        )
        discovery_checks["site-index/index.html"] += (
            "discovery-status.json",
            "Machine-readable discovery",
            "cannot clear or resubmit a sitemap",
            "November 30, 2026",
        )
        # December 1 materially updates the guide and gear hubs plus every
        # contextual parent page. Normalize yesterday's current-date markers
        # to this release while retaining all substantive historical gates.
        discovery_checks["gear/index.html"] = tuple(
            "2026-12-01" if marker == "2026-11-30" else marker
            for marker in discovery_checks["gear/index.html"]
            if marker != "All 50"
        ) + (
            "home-grow-ppe-eye-hand-respiratory-protection-guide/",
            "Choose eye, hand, and respiratory protection",
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 1, 2026" if marker == "Policy reviewed November 30, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Extract-term comparison boundaries",
            "Home-grow PPE buying boundaries",
            "Dispensary return and refund boundaries",
        )
        discovery_checks["index.html"] += (
            "guides/live-resin-live-rosin-distillate-comparison/",
            "gear/home-grow-ppe-eye-hand-respiratory-protection-guide/",
            "guides/cannabis-dispensary-return-refund-product-problem-checklist/",
        )
        discovery_checks["guides/index.html"] += (
            "live-resin-live-rosin-distillate-comparison/",
            "cannabis-dispensary-return-refund-product-problem-checklist/",
            'data-updated="2026-12-01"',
        )
        discovery_checks["guides/live-resin-live-rosin-distillate-comparison/index.html"] = (
            "Put the terms in the right evidence lane",
            "Trace input → separation → refinement → finished product",
            "New York OCM: 2026 product-category crosswalk",
            "California DCC: Manufacturing license types",
            "A process word can describe a lane",
        )
        discovery_checks["gear/home-grow-ppe-eye-hand-respiratory-protection-guide/index.html"] = (
            "Do not shop before controlling the source",
            "Build a task-to-hazard map",
            "NIOSH: Eye safety",
            "OSHA: Respirator selection",
            "No exact product, merchant, price, rating, discount, or affiliate link is recommended",
        )
        discovery_checks["guides/cannabis-dispensary-return-refund-product-problem-checklist/index.html"] = (
            "Protect health, access, and evidence first",
            "Classify the case before choosing a route",
            "California DCC: What consumers need to know about recalls",
            "CFPB: Credit-card charge disputes",
            "do not claim a universal refund right",
        )
        # December 2 adds three distinct resources and decision-first evidence
        # paths through the guide, gear, and strain hubs. Advance the current
        # release markers while retaining all historical checks above.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-02" if marker == "2026-12-01" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["strains/index.html"] = tuple(
            '"dateModified":"2026-12-02"' if marker == '"dateModified":"2026-11-30"' else marker
            for marker in discovery_checks["strains/index.html"]
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 2, 2026" if marker == "Policy reviewed December 1, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Clinical-trial registry boundaries",
            "Humidifier comparison boundaries",
            "Discovery and sitemap boundaries",
        )
        discovery_checks["index.html"] = tuple(
            marker for marker in discovery_checks["index.html"]
            if marker not in {
                "guides/live-resin-live-rosin-distillate-comparison/",
                "gear/home-grow-ppe-eye-hand-respiratory-protection-guide/",
                "guides/cannabis-dispensary-return-refund-product-problem-checklist/",
            }
        ) + (
            "guides/cannabis-clinical-trial-finder-record-reading-guide/",
            "gear/home-grow-humidifier-buying-safety-guide/",
            "EVIDENCE + TOOLS PATH",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-clinical-trial-finder-record-reading-guide/",
            "Move from a question to the source that can answer it",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-humidifier-buying-safety-guide/",
            "Choose a humidifier system",
        )
        # December 3 adds three distinct reader resources plus a search-quality
        # improvement. Advance only the surfaces materially changed today.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-03" if marker == "2026-12-02" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["strains/index.html"] = tuple(
            '"dateModified":"2026-12-03"' if marker == '"dateModified":"2026-12-02"' else marker
            for marker in discovery_checks["strains/index.html"]
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 3, 2026" if marker == "Policy reviewed December 2, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Home-grow electrical planning boundaries",
            "Mints, lozenges, and dissolvables boundaries",
            "Accession-observation boundaries",
            "Search terminology boundaries",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-mints-lozenges-dissolvables-label-guide/",
            "Cannabis mints, lozenges, and dissolvables",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-electrical-load-circuit-planner/",
            "Plan a home-grow electrical system",
        )
        discovery_checks["strains/index.html"] += (
            "tcb-s1-cbd-hemp/",
            "TCB S1 CBD Hemp Germplasm Field Note",
        )
        discovery_checks["guides/cannabis-clinical-trial-finder-record-reading-guide/index.html"] = (
            "Search by the question—not the promise",
            "Build one study card",
            "Keep five evidence states separate",
            "ClinicalTrials.gov: How to Read a Study Record",
            "HHS OHRP: Questions to Ask About Research Participation",
        )
        discovery_checks["gear/home-grow-humidifier-buying-safety-guide/index.html"] = (
            "Prove the moisture job first",
            "Compare delivery types by their real burden",
            "Run a clean return-window test",
            "U.S. EPA: Use and Care of Home Humidifiers",
            "No merchant, exact model, live price, rating, discount, stock claim, affiliate link, or winner appears here",
        )
        discovery_checks["strains/falkowski-cbd-mix-hemp/index.html"] = (
            "Read the accession. Keep the mix a mix.",
            "Separate six identities before transferring a claim",
            "npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=2137333",
            "No verified cultivar photograph",
            "not a cannabinoid guarantee",
        )
        discovery_checks["strains/tcb-s1-cbd-hemp/index.html"] = (
            "Keep the accession. Keep the limits.",
            "Separate the record's six evidence objects",
            "Translate the 2024 record without promoting it",
            "npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=2139571",
            "No verified cultivar photograph",
        )
        # December 4 expands three deliberately different reader problems and
        # advances only the hubs and trust surfaces changed by this release.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-04" if marker == "2026-12-03" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 4, 2026" if marker == "Policy reviewed December 3, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Cannabis-and-caffeine boundaries",
            "Public-venue planning boundaries",
            "Gift and commercial-intent boundaries",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-caffeine-co-use-energy-drinks-guide/",
            "Cannabis and caffeine",
            "cannabis-concert-festival-stadium-venue-safety-checklist/",
            "Cannabis at concerts, festivals, and stadiums",
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-accessory-gift-buying-guide/",
            "Choose an accessory gift without guessing",
        )
        discovery_checks["guides/cannabis-caffeine-co-use-energy-drinks-guide/index.html"] = (
            "Two substances. One honest clock.",
            "Do not turn caffeine into an impairment test",
            "Audit the caffeine label without pretending it is complete",
            "FDA: Spilling the Beans on Caffeine",
            "Awake is not the same as unimpaired",
        )
        discovery_checks["guides/cannabis-concert-festival-stadium-venue-safety-checklist/index.html"] = (
            "Verify the venue. Plan the exit.",
            "Verify the rule owner—not a crowd rumor",
            "Run the leave-it-home gate",
            "CDC Yellow Book: Mass Gatherings",
            "Protect the sober ride from the first decision",
        )
        discovery_checks["gear/cannabis-accessory-gift-buying-guide/index.html"] = (
            "Gift the solved problem. Not the theme.",
            "Pass the permission gate before the product gate",
            "Make the return path part of the gift",
            "FTC: Buying From an Online Marketplace",
            "No merchant, model, price, discount, score, product image, stock claim, personal test, or affiliate link appears here",
        )
        # December 5 expands employment, lawful home-grow cleanup, and a
        # mature commercial-intent accessory page without duplicating the
        # already-reinforced Search Console clusters.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-05" if marker == "2026-12-04" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 5, 2026" if marker == "Policy reviewed December 4, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Workplace content distinguishes written policy",
            "Home-grow cleanup separates plant material",
            "Glassware guidance compares exact-system fit",
            "Source-review ledger",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-workplace-policy-testing-safety-handoff/",
            "Cannabis workplace policy, testing, and safety",
            "home-grow-crop-waste-compost-disposal-guide/",
            "Crop waste, compost, and disposal",
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-glass-pipe-water-pipe-buying-guide/",
            "Compare a pipe or water pipe",
        )
        discovery_checks["guides/cannabis-workplace-policy-testing-safety-handoff/index.html"] = (
            "Name the workplace question. Then use the right lane.",
            "Classify the work before interpreting the rule",
            "Audit the current written policy as a system",
            "Respond to a safety concern without diagnosing",
            "CDC/NIOSH: Cannabis Use and Workers",
        )
        discovery_checks["guides/home-grow-crop-waste-compost-disposal-guide/index.html"] = (
            "Name the waste. Protect the next system.",
            "Use a conservative home-compost gate",
            "Treat spent media as a composition record",
            "EPA: Household Hazardous Waste",
            "No drain, storm sewer, yard, street, or water-body dumping",
        )
        discovery_checks["gear/cannabis-glass-pipe-water-pipe-buying-guide/index.html"] = (
            "Build the exact-system record before comparing",
            "Compare three options—including no purchase",
            "Run the unused acceptance test before the return clock expires",
            "CPSC: Recalls and Product Safety Warnings",
            "https://www.iso.org/standard/24774.html",
            "active affiliate-link count remains zero",
        )
        # December 6 adds a clinical-emergency communication asset, a
        # product-neutral measurement guide, and an evidence-bounded CBD-hemp
        # field-trial profile. Publisher-trust metadata is improved alongside
        # those three new URLs.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-06" if marker == "2026-12-05" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 6, 2026" if marker == "Policy reviewed December 5, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "Publisher identity and trust-schema boundary",
            "Emergency content leads with 911 and Poison Help",
            "Soil-moisture coverage keeps container weight",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-emergency-care-handoff-record/",
            "Emergency care handoff record",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-soil-moisture-meter-sensor-buying-guide/",
            "Choose a soil-moisture measurement system",
        )
        discovery_checks["strains/index.html"] = tuple(
            '"dateModified":"2026-12-06"' if marker == '"dateModified":"2026-12-03"' else marker
            for marker in discovery_checks["strains/index.html"]
        ) + (
            "queen-dream-cbd-hemp/",
            "Queen Dream CBD Hemp Field-Trial Note",
        )
        discovery_checks["guides/cannabis-emergency-care-handoff-record/index.html"] = (
            "Get help first. Build the handoff second.",
            "Use the help lane before the record lane",
            "Copy or print the one-page handoff card",
            "Poison Control: First Aid for Poisonings",
            "do not wait to finish this worksheet",
        )
        discovery_checks["gear/home-grow-soil-moisture-meter-sensor-buying-guide/index.html"] = (
            "Measure the root zone. Not the gadget story.",
            "Keep sensor types and claims in separate lanes",
            "Run a response and repeatability check",
            "University of Minnesota Extension: Soil Moisture Sensors",
            "No affiliate link was added",
        )
        discovery_checks["strains/queen-dream-cbd-hemp/index.html"] = (
            "Read the trial. Keep its borders.",
            "Separate five evidence objects",
            "A cultivar name never clears a crop",
            "University of Arizona Cooperative Extension: 2020 CBD Hemp Variety Trial",
            "No verified cultivar photograph",
        )
        # December 7 adds a respiratory action-plan handoff, a product-neutral
        # leak-protection buying system, and an explicit health decision map.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-07" if marker == "2026-12-06" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 7, 2026" if marker == "Policy reviewed December 6, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 7 respiratory, leak-control, and cultivar-record protocol",
            "Respiratory coverage puts emergency signs",
            "Leak-control coverage separates point sensors",
        )
        discovery_checks["guides/index.html"] += (
            "HEALTH DECISION MAP",
            "cannabis-asthma-copd-respiratory-symptom-guide/",
            "Cannabis, asthma, and COPD safety",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-leak-detector-water-shutoff-buying-guide/",
            "Choose leak detection and shutoff protection",
        )
        # December 8 keeps the prior release checks and advances the two hubs,
        # policy, and new-page discovery markers to the active publication.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-08" if marker == "2026-12-07" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 8, 2026" if marker == "Policy reviewed December 7, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 8 ADHD, temporary-lodging, and contact-surface protocol",
            "ADHD coverage separates diagnosis",
            "Temporary-lodging coverage keeps jurisdiction law",
            "Contact-surface coverage requires exact material",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-adhd-evidence-medication-safety-guide/",
            "Cannabis and ADHD evidence",
            "cannabis-hotel-vacation-rental-safety-checklist/",
            "Cannabis at hotels and vacation rentals",
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-parchment-silicone-nonstick-surface-buying-guide/",
            "Choose parchment or a reusable work surface",
        )
        # December 9 advances the active guide and gear collections, adds a
        # reusable release-integrity contract, and verifies three distinct
        # decision resources rather than a single query-family expansion.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-09" if marker == "2026-12-08" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 9, 2026" if marker == "Policy reviewed December 8, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 9 autism, THCV, and water-evidence protocol",
            "exactly three genuinely new manifest pages",
            "exact source-ledger parity",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-autism-evidence-caregiver-safety-guide/",
            "Cannabis and autism evidence",
            "thcv-products-label-evidence-guide/",
            "THCV products and evidence",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-water-quality-test-treatment-buying-guide/",
            "Choose water tests and treatment from evidence",
        )
        # December 10 advances the active collections with three distinct new
        # reader decisions while materially strengthening the established
        # vape and 510 lifecycle paths.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-10" if marker == "2026-12-09" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 10, 2026" if marker == "Policy reviewed December 9, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 10 lifecycle, food-storage, and noise protocol",
            "a 510 thread, QR code, report, package, or recycling symbol is not system clearance",
            "occupational sources do not become a home legal limit",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-vape-leak-clog-burnt-taste-return-decision-guide/",
            "Vape leaks, clogs, damage, and returns",
            "homemade-cannabis-infused-food-storage-safety-checklist/",
            "Homemade infused-food storage",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-noise-vibration-measurement-control-buying-guide/",
            "Measure and control grow-room noise",
        )
        # December 11 advances the active guide and gear collections with
        # three inventory-gap decisions and preserves the prior release gates.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-11" if marker == "2026-12-10" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 11, 2026" if marker == "Policy reviewed December 10, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 11 program-policy, transplant and connected-camera protocol",
            "never predicts eligibility or recommends changing treatment",
            "minimum monitoring job",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-cbd-organ-transplant-care-safety-guide/",
            "Cannabis, CBD, and organ transplant care",
            "cannabis-college-campus-dorm-policy-verification-guide/",
            "Cannabis on campus and in dorms",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-camera-timelapse-remote-monitor-privacy-buying-guide/",
            "Choose a camera or timelapse system",
        )
        # December 12 adds one evidence-supported Search Console response,
        # one seasonal authority asset, and one product-neutral commercial
        # comparison without repeating the December 10–11 clusters.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-12" if marker == "2026-12-11" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 12, 2026" if marker == "Policy reviewed December 11, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 12 terminology, winter-trip and heating protocol",
            "jurisdiction-specific regulatory category",
            "measured room need",
        )
        discovery_checks["guides/index.html"] += (
            "adult-use-cannabis-meaning-law-verification-guide/",
            "What adult-use cannabis means",
            "cannabis-ski-resort-winter-sports-safety-policy-checklist/",
            "Cannabis at ski resorts and winter trips",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-heater-thermostat-freeze-protection-buying-guide/",
            "Choose grow-room heat and freeze protection",
        )
        # December 13 responds to stale Search Console discovery records with
        # a verifiable sitemap-index surface, then expands into distinct
        # medical-program verification and storage-system decisions.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-13" if marker == "2026-12-12" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 13, 2026" if marker == "Policy reviewed December 12, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 13 cultivar-record, provider-verification, storage-system and sitemap-index protocol",
            "independently verifies the practitioner's professional license",
            "standards-compliant sitemap index",
        )
        discovery_checks["guides/index.html"] += (
            "medical-cannabis-telehealth-certification-verification-guide/",
            "Medical cannabis telehealth and certification verification",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-shelving-rack-storage-buying-guide/",
            "Choose shelving, racks and work surfaces",
        )
        # December 14 rejects weak repeat analytics signals and publishes three
        # distinct decision assets: laboratory scope, certification claims,
        # and a measured container system.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-14" if marker == "2026-12-13" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 14, 2026" if marker == "Policy reviewed December 13, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 14 laboratory, certification-claim and container-system protocol",
            "keeps regulator licensing, accreditation certificates, accreditation scopes",
            "treats the pot, media, irrigation, drainage, capture, wet load",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-testing-laboratory-license-accreditation-verification-guide/",
            "Verify a cannabis testing laboratory",
            "organic-cannabis-ocal-clean-grown-claims-verification-guide/",
            "Verify organic cannabis and OCal claims",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-pots-containers-saucers-buying-guide/",
            "Choose pots, containers, and saucers",
        )
        # December 15 expands three unrelated decisions: dental handoff,
        # installed odor-control air path, and outdoor trip planning.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-15" if marker == "2026-12-14" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 15, 2026" if marker == "Policy reviewed December 14, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 15 dental-handoff, carbon-air-path and outdoor-trip protocol",
            "separates routine care, urgent care, local anesthetic, nitrous",
            "binds each decision to the exact land owner, jurisdiction, route",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-dentist-dental-appointment-sedation-safety-guide/",
            "Cannabis before a dentist appointment",
            "cannabis-camping-hiking-outdoor-trip-safety-checklist/",
            "Cannabis camping and hiking safety",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-carbon-filter-ducting-odor-control-buying-guide/",
            "Choose a carbon-filter and ducting system",
        )
        # December 16 broadens three distinct authority lanes: destination
        # medical access, fertilizer-system shopping, and metered formats.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-16" if marker == "2026-12-15" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 16, 2026" if marker == "Policy reviewed December 15, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 16 visitor-access, fertilizer-system and metered-format protocol",
            "recognition, temporary registration, purchase, eligibility",
            "reconciles label units but never recommends a dose",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 16, 2026",
            "As of December 16, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["guides/index.html"] += (
            "medical-cannabis-visiting-patient-reciprocity-verification-guide/",
            "Medical cannabis reciprocity for visitors",
            "cannabis-metered-dose-inhaler-oral-spray-label-guide/",
            "Cannabis inhalers and oral sprays",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-nutrient-fertilizer-label-mixing-buying-guide/",
            "Choose a nutrient and fertilizer system",
        )
        discovery_checks["guides/medical-cannabis-visiting-patient-reciprocity-verification-guide/index.html"] = (
            "Break “reciprocity” into eight separate answers",
            "Build the destination decision card",
            "Requires Regulations",
            "Sources reviewed December 16, 2026",
        )
        discovery_checks["gear/home-grow-nutrient-fertilizer-label-mixing-buying-guide/index.html"] = (
            "Build the feed-system card before shopping",
            "Audit the registered label—not the front panel",
            "Compare three exact systems before checkout",
            "No merchant, brand, exact product, live price",
        )
        discovery_checks["guides/cannabis-metered-dose-inhaler-oral-spray-label-guide/index.html"] = (
            "Separate route from device and marketing",
            "Rebuild the actuation math without selecting a dose",
            "Cannabis inhalers and oral sprays are not substitutes",
            "FDA: Route of Administration",
        )
        # December 17 preserves the one Search Console-tested URL, expands
        # medication-label authority, and explores a distinct grow-system job.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-17" if marker == "2026-12-16" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 17, 2026" if marker == "Policy reviewed December 16, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 17 active-ingredient, propagation-system and search-performance protocol",
            "never generates a compatibility verdict or dose",
            "preserves the established vape-disposal URL",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 17, 2026",
            "As of December 17, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-otc-cold-flu-medicine-label-safety-guide/",
            "Cannabis and OTC cold medicine",
        )
        discovery_checks["gear/index.html"] += (
            "home-grow-seedling-propagation-tray-heat-mat-buying-guide/",
            "Choose a seedling tray and heat-mat system",
        )
        discovery_checks["guides/cannabis-otc-cold-flu-medicine-label-safety-guide/index.html"] = (
            "Build one active-ingredient ledger",
            "Stop duplicate exposure before doing interaction math",
            "Ask a question a pharmacist can actually answer",
            "Sources reviewed December 17, 2026",
        )
        discovery_checks["gear/home-grow-seedling-propagation-tray-heat-mat-buying-guide/index.html"] = (
            "Build the station card before comparing kits",
            "Measure the entire stack—not one tray",
            "Run a dry return-window acceptance test",
            "No product, brand or merchant was tested or ranked",
        )
        discovery_checks["gear/cannabis-vape-battery-cartridge-disposal-guide/index.html"] = (
            "The short answer by item",
            "Copy the local acceptance record",
            "Sources reviewed December 17, 2026",
            "U.S. EPA: Used Lithium-Ion Batteries",
        )
        # December 18 turns the current sitemap-error signal into stronger
        # crawl paths, adds a primary-source net-quantity reference, and tests
        # a distinct product-neutral accessory intent without repeating vape,
        # medicine, or propagation coverage.
        for _hub in ("gear/index.html", "guides/index.html"):
            discovery_checks[_hub] = tuple(
                "2026-12-18" if marker == "2026-12-17" else marker
                for marker in discovery_checks[_hub]
            )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 18, 2026" if marker == "Policy reviewed December 17, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 18 format-map, net-quantity and accessory-claim protocol",
            "keeps form, regulated class, intended route, device, label basis and marketing claim separate",
            "distinguishes declared net contents, gross weight, actual tare",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 18, 2026",
            "As of December 18, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["guides/index.html"] += (
            "cannabis-product-format-route-label-decision-map/",
            "Cannabis product-format decision map",
            "cannabis-package-net-weight-short-fill-evidence-guide/",
            "Cannabis net weight and short-fill guide",
        )
        discovery_checks["gear/index.html"] += (
            "cannabis-filter-tip-crutch-buying-guide/",
            "Choose a filter tip or crutch",
        )
        discovery_checks["guides/cannabis-product-format-route-label-decision-map/index.html"] = (
            "Use the format map before the menu",
            "Keep five commonly collapsed fields separate",
            "Use the smallest guide that owns the next decision",
            "Sources reviewed December 18, 2026",
        )
        discovery_checks["guides/cannabis-package-net-weight-short-fill-evidence-guide/index.html"] = (
            "Preserve the unopened record before weighing",
            "Do not confuse gross, tare and net",
            "Do not invent a universal tolerance",
            "NIST Handbook 133: Current Edition",
            "Sources reviewed December 18, 2026",
        )
        discovery_checks["gear/cannabis-filter-tip-crutch-buying-guide/index.html"] = (
            "Name the job before the material",
            "Do not invent filtration.",
            "Calculate cost per usable tip—not pack price",
            "Active affiliate links: none",
            "Sources reviewed December 18, 2026",
        )
        # December 19 adds a licensed-checkout privacy route, a foundational
        # retail-weight reference, and a distinct sober-role water plan. Only
        # the guide library changed; the gear library retains its December 18
        # material-review date.
        discovery_checks["guides/index.html"] = tuple(
            "2026-12-19" if marker == "2026-12-18" else marker
            for marker in discovery_checks["guides/index.html"]
        ) + (
            "cannabis-dispensary-id-scan-checkout-privacy-guide/",
            "Dispensary ID checks, scans, and privacy",
            "cannabis-weights-eighth-quarter-ounce-gram-guide/",
            "Cannabis weights: grams, eighths, and ounces",
            "cannabis-pool-hot-tub-boating-water-safety-plan/",
            "Cannabis water-safety plan",
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 19, 2026" if marker == "Policy reviewed December 18, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 19 unit-language, ID-data and water-safety protocol",
            "visual inspection, transaction scanning, copying, customer profiles, delivery records and optional loyalty consent",
            "rejects elapsed time as clearance",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 19, 2026",
            "As of December 19, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["guides/cannabis-dispensary-id-scan-checkout-privacy-guide/index.html"] = (
            "Name the ID action before deciding what it means",
            "Ask seven questions before an optional profile",
            "Sources reviewed December 19, 2026",
        )
        discovery_checks["guides/cannabis-weights-eighth-quarter-ounce-gram-guide/index.html"] = (
            "Use the exact reference before the retail shorthand",
            "Keep six different quantity questions separate",
            "Sources reviewed December 19, 2026",
        )
        discovery_checks["guides/cannabis-pool-hot-tub-boating-water-safety-plan/index.html"] = (
            "Assign the safety-critical roles before access opens",
            "Do not turn time into a water-clearance rule",
            "Sources reviewed December 19, 2026",
        )
        # December 20 restores the missing global Start Here destination and
        # adds two deliberately separate evidence and cultivation-shopping
        # lanes. No gear detail page changed materially.
        discovery_checks["guides/index.html"] = tuple(
            "2026-12-20" if marker == "2026-12-19" else marker
            for marker in discovery_checks["guides/index.html"]
        ) + (
            "cannabis-entourage-effect-evidence-guide/",
            "Cannabis entourage effect: evidence guide",
            "autoflower-vs-photoperiod-cannabis-seed-buying-guide/",
            "Autoflower vs photoperiod cannabis seeds",
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 20, 2026" if marker == "Policy reviewed December 19, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 20 discovery, interaction-evidence and flowering-system protocol",
            "observed effects, additivity, synergy, antagonism and benefit",
            "Six established pages now provide reciprocal contextual paths",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 20, 2026",
            "As of December 20, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["start-here/index.html"] = (
            "Route the question before opening a menu",
            "Build the brief",
            "Run the ten-gate checkout",
            "Sources reviewed December 20, 2026",
        )
        discovery_checks["guides/cannabis-entourage-effect-evidence-guide/index.html"] = (
            "Translate the claim into a testable interaction",
            "Keep each evidence layer in its lane",
            "Use the THC-plus-CBD oral study as a warning against shortcuts",
            "Sources reviewed December 20, 2026",
        )
        discovery_checks["guides/autoflower-vs-photoperiod-cannabis-seed-buying-guide/index.html"] = (
            "Translate the two shelf terms",
            "Keep hemp flowering research inside its evidence boundary",
            "Compare the complete first-cycle system",
            "Sources reviewed December 20, 2026",
        )
        # December 21 uses one supported Search Console signal to improve the
        # established 510 page, then expands two deliberately separate plant
        # biology and product-route lanes.
        discovery_checks["guides/index.html"] = tuple(
            "2026-12-21" if marker == "2026-12-20" else marker
            for marker in discovery_checks["guides/index.html"]
        ) + (
            "cannabis-plant-sex-male-female-pollen-field-guide/",
            "Male vs female cannabis plants and pollen",
            "sublingual-vs-swallowed-cannabis-oil-label-guide/",
            "Sublingual vs swallowed cannabis oil",
        )
        discovery_checks["gear/index.html"] = tuple(
            "2026-12-21" if marker == "2026-12-18" else marker
            for marker in discovery_checks["gear/index.html"]
        ) + (
            "510-thread-vape-battery-safety/",
            "Choose a 510-thread battery",
        )
        discovery_checks["editorial-policy/index.html"] = tuple(
            "Policy reviewed December 21, 2026" if marker == "Policy reviewed December 20, 2026" else marker
            for marker in discovery_checks["editorial-policy/index.html"]
        ) + (
            "December 21 compatibility, plant-observation, route-label and cultivar-record protocol",
            "repeated node-level morphology",
            "Futura 75's official variety record",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 21, 2026",
            "As of December 21, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["gear/510-thread-vape-battery-safety/index.html"] = (
            "Clear four gates before a 510 battery reaches the cart",
            "Compare two exact models without inventing a winner",
            "Use the comparison as the conversion path",
            "Sources reviewed December 21, 2026",
        )
        discovery_checks["guides/cannabis-plant-sex-male-female-pollen-field-guide/index.html"] = (
            "Use a morphology matrix—not plant folklore",
            "Build a repeatable node-level observation log",
            "Treat pollen as a shared-air event",
            "Sources reviewed December 21, 2026",
        )
        discovery_checks["guides/sublingual-vs-swallowed-cannabis-oil-label-guide/index.html"] = (
            "Classify the route from the exact directions",
            "Check concentration without turning it into a dose recommendation",
            "Use a no-guess checkout screen",
            "Sources reviewed December 21, 2026",
        )
        discovery_checks["site-index/index.html"] = (
            "2026-12-14",
            "sitemap-index.xml",
            "standards-compliant sitemap index",
            "cannot clear, resubmit or certify a sitemap",
        )
        discovery_checks["strains/index.html"] = tuple(
            '"dateModified":"2026-12-22"' if marker.startswith('"dateModified":"2026-12-') else marker
            for marker in discovery_checks["strains/index.html"]
        ) + (
            "berry-blossom-cbd-hemp/",
            "Berry Blossom CBD Hemp Public-Record Field Note",
            "dutch-delight-cbd-hemp/",
            "Dutch Delight CBD Hemp Research Field Note",
            "futura-75-industrial-hemp/",
            "Futura 75 Industrial Hemp Cultivar Field Note",
        )
        discovery_checks["strains/futura-75-industrial-hemp/index.html"] = (
            "The evidence-bounded profile",
            "Understand what a control variety does",
            "Build the identity-to-product evidence chain",
            "Sources reviewed December 21, 2026",
            "No verified cultivar photograph",
        )
        # December 22 contains exactly three genuinely new pages: one
        # Search-Console-adjacent packaging guide, one cross-border hemp field
        # note, and one whole-formula ingredient explainer. Established-page
        # accessibility and source-integrity improvements remain improvements.
        discovery_checks["guides/index.html"] = (
            '"dateModified":"2026-12-22"',
            "cannabis-packaging-recycling-disposal-guide/",
            "Cannabis packaging recycling and disposal",
            "cannabis-carrier-oils-inactive-ingredients-label-guide/",
            "Cannabis and CBD carrier oils",
        )
        discovery_checks["gear/index.html"] = (
            '"dateModified":"2026-12-22"',
            "cannabis-accessibility-tools-buying-guide/",
            "Choose an accessibility aid without defeating package safety",
        )
        discovery_checks["editorial-policy/index.html"] = (
            "Policy reviewed December 22, 2026",
            "December 22 whole-formula, cross-border cultivar and packaging lifecycle protocol",
            "confirmed 404 destinations",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 22, 2026",
            "As of December 22, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["guides/cannabis-packaging-recycling-disposal-guide/index.html"] = (
            "Use a component-by-component route matrix",
            "Make the local acceptance call answerable",
            "Read environmental claims without turning them into permission",
            "Sources reviewed December 22, 2026",
        )
        discovery_checks["guides/cannabis-carrier-oils-inactive-ingredients-label-guide/index.html"] = (
            "Map the complete formula before judging one ingredient",
            "Run the ingredient and allergen screen as two passes",
            "Copy the finished-formula record",
            "Sources reviewed December 22, 2026",
        )
        discovery_checks["strains/carmagnola-industrial-hemp/index.html"] = (
            "Read four official records as four different tools",
            "Build the cultivar-to-product evidence chain",
            "Use a no-guess seed or product screen",
            "Sources reviewed December 22, 2026",
            "No verified cultivar photograph",
        )
        discovery_checks["gear/cannabis-accessibility-tools-buying-guide/index.html"] = (
            "Clear six gates before checkout",
            "Use an empty-package acceptance test before the return window closes",
            "Compare the first-year system—not the gadget price",
            "Sources reviewed December 22, 2026",
        )
        discovery_checks["guides/cannabis-asthma-copd-respiratory-symptom-guide/index.html"] = (
            "Protect the breath. Preserve the evidence.",
            "Use the breathing-safety gate before the worksheet",
            "Copy or print the respiratory exposure handoff",
            "CDC: Cannabis and Lung Health",
            "A route change is a clinician conversation",
        )
        discovery_checks["gear/home-grow-leak-detector-water-shutoff-buying-guide/index.html"] = (
            "Map the leak. Then choose the control.",
            "Match the technology to the failure",
            "Compare three complete options—including no purchase",
            "EPA WaterSense: Leak Detection Guide for Homeowners",
            "No product, model, merchant, image, price, rating, or affiliate offer was tested, ranked, or endorsed",
        )
        discovery_checks["strains/berry-blossom-cbd-hemp/index.html"] = (
            "One name. Five evidence lanes.",
            "Keep six objects separate",
            "Read the public records side by side",
            "Utah State University Extension: Outdoor Floral Hemp Research",
            "No verified cultivar photograph",
        )
        discovery_checks["guides/cannabis-adhd-evidence-medication-safety-guide/index.html"] = (
            "Protect the plan. Test the claim.",
            "Identify the claim before judging it",
            "Measure function instead of the feeling label",
            "NIMH: Attention-Deficit/Hyperactivity Disorder",
            "Cannabis is not an evidence-supported ADHD treatment",
        )
        discovery_checks["guides/cannabis-hotel-vacation-rental-safety-checklist/index.html"] = (
            "Temporary room. Permanent consequences.",
            "Verify the full permission stack",
            "Close the room before checkout",
            "U.S. Fire Administration: Hotel and Vacation Rental Fire Safety",
            "Odor control does not create permission",
        )
        discovery_checks["gear/cannabis-parchment-silicone-nonstick-surface-buying-guide/index.html"] = (
            "Match the surface. To the process.",
            "Do not shop by ‘nonstick’ alone",
            "Require an evidence packet, not a badge",
            "FDA: Food Packaging and Food-Contact Substances",
            "No sheet, roll, mat, coating, brand, merchant, image, price, rating, or affiliate offer was tested, ranked, or endorsed",
        )
        discovery_checks["guides/cannabis-autism-evidence-caregiver-safety-guide/index.html"] = (
            "Name the outcome.",
            "Turn one broad claim into a testable question",
            "Use an outcome translator",
            "CDC: About Autism Spectrum Disorder",
            "FDA has not approved cannabis to treat autism",
        )
        discovery_checks["guides/thcv-products-label-evidence-guide/index.html"] = (
            "Read the V.",
            "Build the identity before reading the effect",
            "Use a no-hype shopping screen",
            "NIH PubChem: Tetrahydrocannabivarin",
            "does not prove that a retail gummy causes weight loss",
        )
        discovery_checks["gear/home-grow-water-quality-test-treatment-buying-guide/index.html"] = (
            "Test the source.",
            "Match the test to the decision",
            "Compare five honest options",
            "EPA: Consumer Confidence Reports",
            "No product, model, merchant, image, price, rating, or affiliate offer was tested, ranked, or endorsed",
        )
        # December 23 publishes exactly three distinct pages, materially
        # expands an established commercial-intent path, and turns the
        # Search Console sitemap signal into section-level crawl diagnostics.
        discovery_checks["guides/index.html"] = (
            '"dateModified":"' + batch.get("publication_date", "") + '"',
            "synthetic-cannabinoids-k2-spice-safety-guide/",
            "Synthetic cannabinoids, K2 and Spice",
        )
        discovery_checks["gear/index.html"] = (
            '"dateModified":"' + batch.get("publication_date", "") + '"',
            "cannabis-accessory-gift-buying-guide/",
            "home-grow-circulation-fan-airflow-buying-guide/",
            "Choose an accessory gift without guessing",
        )
        checked_surfaces = batch.get("supporting_surfaces", {}) | batch.get("freshness_surfaces", {})
        strain_review = checked_surfaces.get("https://bigbudman.com/strains/", "2026-12-23")
        discovery_checks["strains/index.html"] = tuple(
            f'"dateModified":"{strain_review}"' if marker.startswith('"dateModified":"2026-12-') else marker
            for marker in discovery_checks["strains/index.html"]
        ) + ("anka-industrial-hemp/", "Anka Industrial Hemp Cultivar Field Note")
        discovery_checks["guides/synthetic-cannabinoids-k2-spice-safety-guide/index.html"] = (
            "Use the five-lane terminology map",
            "Use the emergency gate before the terminology lesson",
            "Rebuild the product record without handling experiments",
            "CDC: Cannabis Frequently Asked Questions",
            "Sources reviewed December 23, 2026",
        )
        discovery_checks["gear/cannabis-accessory-gift-buying-guide/index.html"] = (
            "Use a recipient-owned brief before opening a product tab",
            "Run a three-stage acceptance test inside the return window",
            "Move one verified problem into one qualified path",
            "Sources reviewed December 23, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["strains/anka-industrial-hemp/index.html"] = (
            "Read the two state records without merging them",
            "Keep Pennsylvania's numbers inside Pennsylvania's table",
            "Build the cultivar-to-product evidence chain",
            "Pennsylvania Department of Agriculture: Low-Risk Hemp Varieties",
            "No verified cultivar photograph",
        )
        discovery_checks["gear/home-grow-circulation-fan-airflow-buying-guide/index.html"] = (
            "Separate circulation from ventilation",
            "Make the mechanical fit boring",
            "Run a clean, return-safe acceptance test",
            "CPSC: Portable Fan Safety Tips",
            "Active affiliate links: none",
        )
        discovery_checks["editorial-policy/index.html"] = (
            "Policy reviewed December 23, 2026",
            "December 23 synthetic-cannabinoid terminology, gift acceptance and section-sitemap protocol",
            "non-overlapping section sitemaps",
        )
        discovery_checks["affiliate-disclosure/index.html"] = (
            "Commercial status reviewed December 23, 2026",
            "As of December 23, 2026",
            "Active affiliate links: none",
        )
        discovery_checks["site-index/index.html"] = (
            datetime.strptime(batch["publication_date"], "%Y-%m-%d").strftime("%B %d, %Y").replace(" 0", " "),
            "five non-overlapping section sitemaps",
            "sitemap-index.xml",
            "cannot clear, resubmit or certify a sitemap",
        )
        if batch.get("publication_date") == "2026-12-24":
            discovery_checks["guides/why-cannabis-flower-turns-purple/index.html"] = (
                "What two studies actually measured", "Pink Pepper", "2026-12-24",
            )
            discovery_checks["legal/cannabis-federal-property-rules-guide/index.html"] += (
                "The federal-building citation changed", "2026-00927.htm", "section-139.45",
            )
            discovery_checks["gear/cannabis-label-magnifier-task-light-buying-guide/index.html"] += (
                "Try the same label with three setups", "<summary>Check the mock label transcription</summary>",
            )
        if batch.get("publication_date") == "2026-12-25":
            discovery_checks["guides/kief-vs-hash-cannabis-label-guide/index.html"] = (
                "Separate six terms at the shelf", "Match the analyte and units", "Sources reviewed December 25, 2026",
            )
            discovery_checks["gear/air-purifier-cannabis-smoke-odor-guide/index.html"] = (
                "Verify the replacement filter before you buy the purifier", "Replacement-filter references checked December 25, 2026",
            )
            discovery_checks["site-index/index.html"] += tuple(
                f'href="../sitemap-{name}.xml"' for name in ("core","guides","gear","legal","strains")
            )
        if batch.get("publication_date") == "2026-12-26":
            discovery_checks["strains/index.html"] += ("tokyo-plus-cbd-hemp/",)
            discovery_checks["gear/index.html"] += ("broken-cannabis-glass-disposal-guide/",)
            discovery_checks["guides/cannabis-cbd-cruise-packing-policy-guide/index.html"] = (
                "Make one record for the whole itinerary", "Cruise ships", "Sources reviewed December 26, 2026",
            )
            discovery_checks["legal/cannabis-federally-assisted-housing-guide/index.html"] = (
                "Find the right response route from the notice itself", "section-982.554", "section-982.555", "part-966/subpart-B",
            )
            discovery_checks["gear/digital-scale-buying-calibration-guide/index.html"] = (
                "Check gross load and physical fit before choosing a scale", "207 g gross",
            )
        if batch.get("publication_date") == "2026-12-28":
            discovery_checks["strains/index.html"] += ("avidekel-avi-1/",)
            discovery_checks["gear/index.html"] += ("interconnected-smoke-alarm-replacement-guide/",)
            discovery_checks["strains/avidekel-avi-1/index.html"] = (
                "PP34,051", "NCT03328676", "IMAGE WITHHELD", "Sources reviewed December 28, 2026",
            )
            discovery_checks["gear/interconnected-smoke-alarm-replacement-guide/index.html"] = (
                "Confirm the network test", "qualified electrician", "Sources reviewed December 28, 2026",
            )
        for discovery_page, markers in discovery_checks.items():
            discovery_text = (ROOT / discovery_page).read_text(encoding="utf-8")
            for marker in markers:
                if marker not in discovery_text:
                    failures.append(f"{discovery_page}: missing current discovery marker {marker}")
        if "https://www.iso.org/standard/23525.html" in (ROOT / "gear/cannabis-glass-pipe-water-pipe-buying-guide/index.html").read_text(encoding="utf-8"):
            failures.append("Glassware guide still links ISO 3585 to the unrelated ISO/IEC 13961 record")
        for marker in ("data-loupe-comparison", "data-loupe-device", "renderLoupeComparison", "Short ${Math.abs(margin)"):
            if marker not in app: failures.append(f"Loupe comparison script is missing marker: {marker}")
        if '"url":"/guides/terpenes/"' not in search_raw or 'mg g aroma limonene' not in search_raw.lower():
            failures.append("Search index is missing the expanded terpene guide or its panel vocabulary")
        if '"url":"/guides/cannabis-certificate-of-analysis-coa-guide/"' not in search_raw or 'reporting limit' not in search_raw.lower():
            failures.append("Search index is missing the certificate guide or its laboratory-report vocabulary")
        if '"url":"/guides/cannabinoid-hyperemesis-syndrome-warning-signs/"' not in search_raw or 'recurrent vomiting' not in search_raw.lower():
            failures.append("Search index is missing the CHS guide or its warning-sign vocabulary")
        if '"url":"/gear/cannabis-lighter-flame-safety-guide/"' not in search_raw or 'child resistant' not in search_raw.lower():
            failures.append("Search index is missing the lighter guide or its fire-safety vocabulary")
        if '"url":"/guides/cannabis-overconsumption-poisoning-response/"' not in search_raw or 'poison control' not in search_raw.lower():
            failures.append("Search index is missing the overconsumption guide or its response vocabulary")
        if '"url":"/gear/cannabis-gear-comparison-worksheet/"' not in search_raw or 'first-year cost' not in search_raw.lower():
            failures.append("Search index is missing the gear worksheet or its comparison vocabulary")
        if '"url":"/guides/cbd-capsules-softgels-label-buying-guide/"' not in search_raw or 'softgel' not in search_raw.lower():
            failures.append("Search index is missing the CBD capsule guide or its softgel vocabulary")
        if '"url":"/strains/auto-cbg/"' not in search_raw or 'day-neutral' not in search_raw.lower():
            failures.append("Search index is missing the Auto CBG field note or its day-neutral vocabulary")
        if '"url":"/gear/cannabis-inventory-label-record-kit/"' not in search_raw or 'original packaging' not in search_raw.lower():
            failures.append("Search index is missing the cannabis inventory kit or its package-record vocabulary")
        if '"url":"/guides/cbd-products-for-pets-veterinarian-label-guide/"' not in search_raw or 'veterinarian' not in search_raw.lower():
            failures.append("Search index is missing the pet CBD guide or its veterinarian vocabulary")
        if '"url":"/gear/cannabis-vape-battery-cartridge-disposal-guide/"' not in search_raw or 'e-waste' not in search_raw.lower():
            failures.append("Search index is missing the vape disposal guide or its e-waste vocabulary")
        if '"url":"/guides/dot-cannabis-cbd-drug-testing-safety-sensitive-workers/"' not in search_raw or 'return to duty' not in search_raw.lower():
            failures.append("Search index is missing the DOT guide or its return-to-duty vocabulary")
        if '"url":"/guides/cannabis-older-adults-medication-fall-safety/"' not in search_raw or 'falls dizziness' not in search_raw.lower():
            failures.append("Search index is missing the older-adult guide or its fall-safety vocabulary")
        if '"url":"/gear/indoor-cannabis-grow-light-buying-cost-planner/"' not in search_raw or 'ppfd' not in search_raw.lower():
            failures.append("Search index is missing the grow-light planner or its evidence vocabulary")
        if '"url":"/guides/cannabis-smoke-vape-lung-health-guide/"' not in search_raw or 'evali' not in search_raw.lower():
            failures.append("Search index is missing the lung-health guide or its vaping vocabulary")
        if '"url":"/guides/cannabis-pre-roll-infused-label-buying-guide/"' not in search_raw or 'infused pre-roll' not in search_raw.lower():
            failures.append("Search index is missing the pre-roll guide or its product vocabulary")
        if '"url":"/guides/cannabis-terms-label-lab-glossary/"' not in search_raw or 'ppm ppb' not in search_raw.lower():
            failures.append("Search index is missing the glossary or its laboratory vocabulary")
        if '"url":"/guides/cannabis-anxiety-paranoia-psychosis-warning-signs/"' not in search_raw or 'hallucinations delusions' not in search_raw.lower():
            failures.append("Search index is missing the mental-health guide or its warning-sign vocabulary")
        if '"url":"/guides/cannabis-product-price-label-comparison-calculator/"' not in search_raw or 'cost per 100 mg' not in search_raw.lower():
            failures.append("Search index is missing the package comparison calculator or its price vocabulary")
        if '"url":"/guides/cannabis-product-complaint-adverse-event-reporting/"' not in search_raw or 'medwatch' not in search_raw.lower():
            failures.append("Search index is missing the complaint guide or its reporting vocabulary")
        if '"url":"/guides/disposable-vape-vs-510-cartridge-comparison/"' not in search_raw or 'compatibility' not in search_raw.lower():
            failures.append("Search index is missing the vape comparison or its compatibility vocabulary")
        if '"url":"/guides/cbd-hemp-flower-label-legal-guide/"' not in search_raw or 'dry weight' not in search_raw.lower():
            failures.append("Search index is missing the CBD/hemp flower guide or its legal-basis vocabulary")
        if '"url":"/strains/the-wife-cbd-hemp/"' not in search_raw or 'utah' not in search_raw.lower():
            failures.append("Search index is missing The Wife field note or its Utah trial vocabulary")
        if '"url":"/strains/bialobrzeskie-hemp/"' not in search_raw or 'photoperiod' not in search_raw.lower():
            failures.append("Search index is missing Białobrzeskie or its site-year trial vocabulary")
        if '"url":"/guides/cbd-drinks-powders-label-buying-guide/"' not in search_raw or 'drink mix' not in search_raw.lower():
            failures.append("Search index is missing the CBD drinks guide or its format vocabulary")
        if '"url":"/guides/delta-8-thc-label-safety-guide/"' not in search_raw or 'psychoactive' not in search_raw.lower():
            failures.append("Search index is missing the delta-8 guide or its safety vocabulary")
        if '"url":"/guides/cannabis-edible-allergen-ingredient-label-guide/"' not in search_raw or 'cross-contact' not in search_raw.lower():
            failures.append("Search index is missing the edible-allergen guide or its ingredient vocabulary")
        if '"url":"/guides/new-york-home-cannabis-harvest-drying-curing-log/"' not in search_raw or 'postharvest' not in search_raw.lower():
            failures.append("Search index is missing the harvest log or its post-harvest vocabulary")
        if '"url":"/gear/used-cannabis-accessory-buying-safety-guide/"' not in search_raw or 'secondhand' not in search_raw.lower():
            failures.append("Search index is missing the used-accessory guide or its secondhand vocabulary")
        if '"url":"/guides/cannabis-next-day-impairment-evidence-guide/"' not in search_raw or 'residual' not in search_raw.lower():
            failures.append("Search index is missing the next-day impairment guide or its residual-effect vocabulary")
        if '"url":"/guides/cannabis-child-resistant-packaging-home-storage-guide/"' not in search_raw or 'childproof' not in search_raw.lower():
            failures.append("Search index is missing the packaging guide or its child-safety vocabulary")
        if '"url":"/strains/stem-cell-cbg/"' not in search_raw or 'cbga' not in search_raw.lower():
            failures.append("Search index is missing the Stem Cell CBG field note or its chemistry vocabulary")
        if '"url":"/guides/cannabis-cbd-chronic-pain-evidence-guide/"' not in search_raw or 'neuropathic pain' not in search_raw.lower():
            failures.append("Search index is missing the chronic-pain guide or its evidence vocabulary")
        if '"url":"/guides/cannabis-cbd-liver-health-safety-guide/"' not in search_raw or 'liver enzymes' not in search_raw.lower():
            failures.append("Search index is missing the liver-health guide or its evidence vocabulary")
        delta8 = (ROOT / "guides/delta-8-thc-label-safety-guide/index.html").read_text(encoding="utf-8")
        for marker in ('FDA: 5 Things to Know About Delta-8 THC', 'CDC: Cannabis Frequently Asked Questions', 'Use a ten-gate product screen'):
            if marker not in delta8: failures.append(f"Delta-8 guide is missing authority marker: {marker}")
        allergens = (ROOT / "guides/cannabis-edible-allergen-ingredient-label-guide/index.html").read_text(encoding="utf-8")
        for marker in ('FDA: Food Allergies', 'New York OCM: Adopted Part 128 Regulations', 'Use the allergy-aware checkout screen'):
            if marker not in allergens: failures.append(f"Edible-allergen guide is missing authority marker: {marker}")
        packaging = (ROOT / "guides/cannabis-child-resistant-packaging-home-storage-guide/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: Cannabis and Poisoning', 'U.S. CPSC: Poison Prevention Packaging Act Guidance', 'New York OCM: Part 128 Packaging and Labeling Guidance', 'Make the package-to-lock record'):
            if marker not in packaging: failures.append(f"Packaging guide is missing authority marker: {marker}")
        battery = (ROOT / "gear/510-thread-vape-battery-safety/index.html").read_text(encoding="utf-8")
        for marker in ('Build the cartridge–battery–charger record', 'CPSC: Recalls', 'EPA: Dispose of e-cigarettes safely', 'Will any 510 cartridge work with any 510 battery?', 'Compare two exact models without inventing a winner'):
            if marker not in battery: failures.append(f"Battery guide is missing expanded marker: {marker}")
        stem_cell = (ROOT / "strains/stem-cell-cbg/index.html").read_text(encoding="utf-8")
        for marker in ('IMAGE WITHHELD', 'Oregon CBD: Cultivar Catalog', 'USDA AMS: Hemp Laboratory Testing Guidelines', 'Read CBG and CBGA as separate rows', 'Build the five-layer Stem Cell evidence chain', 'Use a lot record before a reputation', 'Check which evidence layers are actually present', 'data-cbg-evidence', 'data-cbg-progress'):
            if marker not in stem_cell: failures.append(f"Stem Cell CBG field note is missing authority marker: {marker}")
        flower = (ROOT / "guides/flower/index.html").read_text(encoding="utf-8")
        for marker in ('Run the twelve-point checkout screen', 'Keep the menu, package, and lot report as three records', 'New York OCM: Cannabis Laboratories', 'No affiliate link or approved tracking ID is configured', 'Price the whole flower system'):
            if marker not in flower: failures.append(f"Flower checklist is missing authority marker: {marker}")
        cancer_claims = (ROOT / "guides/cannabis-cbd-cancer-claims-evidence-guide/index.html").read_text(encoding="utf-8")
        for marker in ('National Cancer Institute: Cannabis and Cannabinoids', 'FDA: Health Fraud Product Database', 'Build the oncology conversation record', 'Run a ten-question cancer-claim screen', 'cannabis-claim-fact-check-worksheet/'):
            if marker not in cancer_claims: failures.append(f"Cancer-claims guide is missing authority marker: {marker}")
        claim_check = (ROOT / "guides/cannabis-claim-fact-check-worksheet/index.html").read_text(encoding="utf-8")
        for marker in ('FTC: Health Products Compliance Guidance', 'FDA: What to Know About Cannabis and CBD Products', 'NIH NCCIH: Cannabis and Cannabinoids', 'Run the nine-part evidence-transfer check', 'Use the one-page claim audit record'):
            if marker not in claim_check: failures.append(f"Claim fact-check worksheet is missing authority marker: {marker}")
        edibles = (ROOT / "guides/edibles/index.html").read_text(encoding="utf-8")
        for marker in ('Run the ten-gate checkout screen', 'New York OCM: Consumers', 'Keep the listing, package, receipt, and lot report separate', 'No brand, seller, product, price, discount, review score, or affiliate link appears'):
            if marker not in edibles: failures.append(f"Expanded edible guide is missing authority marker: {marker}")
        lockbox = (ROOT / "gear/smell-proof-storage/index.html").read_text(encoding="utf-8")
        for marker in ('data-lockbox-comparison', 'data-lock-load-width', 'data-lock-fit', 'data-lock-volume', 'data-lock-unit-cost', 'Math check:'):
            if marker not in lockbox: failures.append(f"Lockbox comparison is missing marker: {marker}")
        if lockbox.count('href="../../guides/cannabis-child-resistant-packaging-home-storage-guide/"') != 1:
            failures.append("Lockbox comparison has a missing or duplicated child-safety related link")
        pet_exposure = (ROOT / "guides/cannabis-and-pets-accidental-exposure/index.html").read_text(encoding="utf-8")
        for marker in ('The no-delay response card', 'Build one exposure handoff record', 'Track the case without running an experiment', 'ASPCA Animal Poison Control Center', 'Merck Veterinary Manual: THC Toxicosis'):
            if marker not in pet_exposure: failures.append(f"Pet exposure action guide is missing authority marker: {marker}")
        stash_jar = (ROOT / "gear/cannabis-stash-jar-buying-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-stash-jar-planner', 'data-jar-diameter', 'data-jar-working', 'data-jar-total', 'Math check:', 'New York OCM: Cannabis Storage Guide'):
            if marker not in stash_jar: failures.append(f"Stash-jar planner is missing marker: {marker}")
        disposal = (ROOT / "guides/cannabis-product-disposal-decision-guide/index.html").read_text(encoding="utf-8")
        for marker in ('Run the stop-before-disposal gate', 'Use the format-first disposal map', 'Copy the disposal handoff card', 'U.S. EPA: Used Lithium-Ion Batteries', 'Connecticut Cannabis: Safe Disposal'):
            if marker not in disposal: failures.append(f"Cannabis disposal guide is missing authority marker: {marker}")
        loyalty = (ROOT / "guides/cannabis-dispensary-loyalty-rewards-value-privacy-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-loyalty-value', 'data-loyalty-spend', 'data-loyalty-net', 'data-loyalty-break-even', 'New York OCM: Adopted Parts 128 and 129', 'Math check:'):
            if marker not in loyalty: failures.append(f"Cannabis loyalty guide is missing value or authority marker: {marker}")
        chronic_pain = (ROOT / "guides/cannabis-cbd-chronic-pain-evidence-guide/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: Cannabis and Chronic Pain', 'AHRQ: Living Systematic Review—2025 Update', 'Build a clinician-ready pain, function, and product record', 'Do not turn population headlines into an opioid plan'):
            if marker not in chronic_pain: failures.append(f"Chronic-pain guide is missing authority marker: {marker}")
        tray = (ROOT / "gear/cannabis-rolling-tray-buying-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-tray-comparison', 'data-tray-task-width', 'data-tray-store-fit', 'data-tray-unit-cost', 'Math check:'):
            if marker not in tray: failures.append(f"Rolling-tray comparison is missing marker: {marker}")
        liver_health = (ROOT / "guides/cannabis-cbd-liver-health-safety-guide/index.html").read_text(encoding="utf-8")
        for marker in ('FDA: CBD Safety in a Randomized Trial', 'DailyMed: Current Epidiolex Label', 'Build one liver, medicine, and product record', 'Run the liver-claim stop screen'):
            if marker not in liver_health: failures.append(f"Liver-health guide is missing authority marker: {marker}")
        humidity = (ROOT / "gear/cannabis-humidity-pack-hygrometer-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-humidity-comparison', 'data-humidity-pack-cost', 'data-humidity-first', 'data-humidity-total', 'Math check:'):
            if marker not in humidity: failures.append(f"Humidity-system comparison is missing marker: {marker}")
        cbd_drinks = (ROOT / "guides/cbd-drinks-powders-label-buying-guide/index.html").read_text(encoding="utf-8")
        for marker in ('FDA: WHAT TO KNOW ABOUT CANNABIS AND CBD PRODUCTS', 'NIH NCCIH: CANNABIS AND CANNABINOIDS', 'CBD PACKAGE TOTAL', 'PACKAGE-TO-GLASS'):
            if marker not in cbd_drinks.upper(): failures.append(f"CBD drinks guide is missing authority marker: {marker}")
        grow_light = (ROOT / "gear/indoor-cannabis-grow-light-buying-cost-planner/index.html").read_text(encoding="utf-8")
        for marker in ('data-grow-light-comparison', 'data-grow-watts', 'data-grow-electricity', 'aria-live="polite"'):
            if marker not in grow_light: failures.append(f"Grow-light planner is missing marker: {marker}")
        older_adult = (ROOT / "guides/cannabis-older-adults-medication-fall-safety/index.html").read_text(encoding="utf-8")
        for marker in ('class="article-actions"', 'National Center for Complementary and Integrative Health'):
            if marker not in older_adult: failures.append(f"Older-adult guide is missing marker: {marker}")
        lung = (ROOT / "guides/cannabis-smoke-vape-lung-health-guide/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: Cannabis and Lung Health', 'NIH/NIDA: Cannabis (Marijuana)', 'EPA: Secondhand Marijuana Smoke'):
            if marker not in lung: failures.append(f"Lung-health guide is missing source marker: {marker}")
        preroll = (ROOT / "guides/cannabis-pre-roll-infused-label-buying-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-preroll-planner', 'data-preroll-price', 'data-preroll-per-gram', 'aria-live="polite"'):
            if marker not in preroll: failures.append(f"Pre-roll worksheet is missing marker: {marker}")
        glossary = (ROOT / "guides/cannabis-terms-label-lab-glossary/index.html").read_text(encoding="utf-8")
        if glossary.count('data-glossary-term') != 48:
            failures.append("Glossary does not contain exactly 48 searchable terms")
        for marker in ('data-glossary-search', 'data-glossary-count', 'data-glossary-empty'):
            if marker not in glossary: failures.append(f"Glossary is missing marker: {marker}")
        mental_health = (ROOT / "guides/cannabis-anxiety-paranoia-psychosis-warning-signs/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: Cannabis and Mental Health', 'SAMHSA: Cannabis Use Disorder in Primary Care', '988 Suicide &amp; Crisis Lifeline', 'SYMPTOM'):
            if marker not in mental_health: failures.append(f"Mental-health guide is missing marker: {marker}")
        comparison = (ROOT / "guides/cannabis-product-price-label-comparison-calculator/index.html").read_text(encoding="utf-8")
        for marker in ('data-package-comparison', 'data-compare-price', 'data-compare-per-unit', 'data-compare-per-quantity', 'data-compare-per-100', 'data-compare-reset'):
            if marker not in comparison: failures.append(f"Package comparison calculator is missing marker: {marker}")
        comparison_app = (ROOT / "assets/js/app-20261102.js").read_text(encoding="utf-8")
        blank_unknown_rule = "const total = price !== null && tax !== null && fee !== null ? price + tax + fee : null;"
        if blank_unknown_rule not in comparison_app:
            failures.append("Package comparison calculator does not preserve blank tax and fee fields as unknown")
        basics = (ROOT / "guides/cannabis-101/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: About Cannabis', 'Build a first-purchase evidence card', 'Keep five label bases separate', 'Finish with storage and a response route'):
            if marker not in basics: failures.append(f"Cannabis 101 guide is missing authority marker: {marker}")
        gear_comparison = (ROOT / "gear/cannabis-gear-comparison-worksheet/index.html").read_text(encoding="utf-8")
        for marker in ('data-gear-cost-comparison', 'data-gear-price', 'data-gear-total', 'data-gear-per-use', 'Math check:'):
            if marker not in gear_comparison: failures.append(f"Gear comparison calculator is missing marker: {marker}")
        edible_math = (ROOT / "guides/cannabis-edible-label-math-checker/index.html").read_text(encoding="utf-8")
        for marker in ('data-edible-math', 'data-edible-thc-serving', 'data-edible-thc-unit', 'data-edible-status', 'data-edible-reset'):
            if marker not in edible_math: failures.append(f"Edible label math checker is missing marker: {marker}")
        vaporizer = (ROOT / "gear/dry-herb-vaporizer-buying-safety-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-vaporizer-cost', 'data-vape-device', 'data-vape-total', 'data-vape-recurring', 'CPSC: Recalls', 'Run the recall and remedy screen before price', '2026 Arizer Solo III recall example', 'Require proof before the checkout button'):
            if marker not in vaporizer: failures.append(f"Dry-herb cost guide is missing marker: {marker}")
        cannabis_allergy = (ROOT / "guides/cannabis-allergy-symptom-exposure-guide/index.html").read_text(encoding="utf-8")
        for marker in ('Use the emergency lane before the evidence lane', 'Keep four exposure lanes separate', 'Use the one-page exposure handoff', 'CDC/NIOSH: Cannabis industry asthma and allergies', 'NIOSH HHE 2023-0102-3434', 'International cannabis-allergy consensus review'):
            if marker not in cannabis_allergy: failures.append(f"Cannabis allergy guide is missing authority marker: {marker}")
        if '"url":"/guides/cannabis-allergy-symptom-exposure-guide/"' not in search_raw or 'occupational' not in search_raw.lower():
            failures.append("Search index is missing the cannabis-allergy guide or its occupational-exposure vocabulary")
        oral_health = (ROOT / "guides/cannabis-dry-mouth-dental-oral-health-guide/index.html").read_text(encoding="utf-8")
        for marker in ('American Dental Association: Cannabis—Oral Health Effects', 'NIH/NIDCR: Dry Mouth', 'Do not arrive intoxicated', 'SYMPTOM'):
            if marker not in oral_health: failures.append(f"Oral-health guide is missing marker: {marker}")
        grinder = (ROOT / "gear/grinders/index.html").read_text(encoding="utf-8")
        for marker in ('data-grinder-cost', 'data-grinder-price', 'data-grinder-total', 'data-grinder-hours', 'FTC: Warranties', 'No grinder was purchased'):
            if marker not in grinder: failures.append(f"Grinder guide is missing marker: {marker}")
        eye_health = (ROOT / "guides/cannabis-glaucoma-eye-pressure-vision-guide/index.html").read_text(encoding="utf-8")
        for marker in ('NIH/National Eye Institute: Glaucoma and Marijuana Use', 'Start with the urgent-vision gate', 'Build one eye, product, and medicine record', 'temporary change in eye pressure'):
            if marker not in eye_health: failures.append(f"Eye-health guide is missing marker: {marker}")
        air_cleaner = (ROOT / "gear/air-purifier-cannabis-smoke-odor-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-air-cleaner-planner', 'data-air-cadr', 'data-air-needed', 'data-air-ach', 'data-air-total', 'Math check:'):
            if marker not in air_cleaner: failures.append(f"Air-cleaner planner is missing marker: {marker}")
        epilepsy = (ROOT / "guides/cannabis-cbd-epilepsy-seizure-care-guide/index.html").read_text(encoding="utf-8")
        for marker in ('CDC: First Aid for Seizures', 'Current Epidiolex Prescribing Information', 'Same molecule does not mean same medicine', 'Build one seizure, medicine, and product record'):
            if marker not in epilepsy: failures.append(f"Epilepsy and seizure-care guide is missing marker: {marker}")
        cleaning = (ROOT / "gear/cannabis-tool-cleaning-kit/index.html").read_text(encoding="utf-8")
        for marker in ('data-cleaning-cost', 'data-cleaning-cycle', 'data-cleaning-total', 'Run the eight-gate checkout screen', 'Math check:'):
            if marker not in cleaning: failures.append(f"Cleaning-kit planner is missing marker: {marker}")
        home_grow_ipm = (ROOT / "guides/new-york-home-cannabis-pest-mold-ipm-guide/index.html").read_text(encoding="utf-8")
        for marker in ('New York OCM: Home Cultivation FAQs', 'U.S. EPA: Integrated Pest Management Principles', 'U.S. EPA: Introduction to Pesticide Labels', 'U.S. EPA: Why Mold Is Growing in a Home', 'Use the IPM decision ladder', 'Run the pesticide-label stop gate'):
            if marker not in home_grow_ipm: failures.append(f"New York home-grow IPM guide is missing marker: {marker}")
        digital_scale = (ROOT / "gear/digital-scale-buying-calibration-guide/index.html").read_text(encoding="utf-8")
        for marker in ('data-scale-check', 'data-scale-reference', 'data-scale-reading', 'data-scale-tolerance-result', 'data-scale-total', 'Math check:'):
            if marker not in digital_scale: failures.append(f"Digital-scale planner is missing marker: {marker}")
        policy = (ROOT / "editorial-policy/index.html").read_text(encoding="utf-8")
        if "Publishing integrity" not in policy or "committed SHA-256 checksum" not in policy:
            failures.append("Editorial policy is missing the source synchronization standard")
        if "Link and section integrity" not in policy or "#section" not in policy:
            failures.append("Editorial policy is missing the URL-fragment validation standard")
        if "Structured-data identity" not in policy or "separate, stable identifiers" not in policy:
            failures.append("Editorial policy is missing the structured-data identity standard")
        if "CSS delivery integrity" not in policy or "render-blocking" not in policy:
            failures.append("Editorial policy is missing the CSS delivery standard")
        if "Breadcrumb identity" not in policy or "BreadcrumbList" not in policy:
            failures.append("Editorial policy is missing the breadcrumb identity standard")
        if "Accessible form defenses" not in policy or "assistive technology" not in policy:
            failures.append("Editorial policy is missing the accessible honeypot standard")
        if "Atom feed authorship" not in policy or "Big Bud Man Editorial Team" not in (ROOT / "feed.xml").read_text(encoding="utf-8"):
            failures.append("Editorial policy or Atom feed is missing the feed authorship standard")
        if "Age-gate focus isolation" not in policy:
            failures.append("Editorial policy is missing the age-gate focus-isolation standard")
        if "Contextual inbound-link floor" not in policy or "Visible citation parity" not in policy or "Heading hierarchy integrity" not in policy or "Print and PDF citation integrity" not in policy or "Forced-color interface integrity" not in policy or "Checked-in source entry-point integrity" not in policy or "Checked-in publication parity" not in policy or "Documented publication-inventory parity" not in policy or "Deployed discovery-response integrity" not in policy or "Search-result review-date parity" not in policy or "Visible publication-history parity" not in policy or "Semantic table-header integrity" not in policy or "Brand-image loading integrity" not in policy or "Mobile-navigation state integrity" not in policy or "Site-search dialog naming integrity" not in policy or "Guide-finder progression integrity" not in policy or "Fresh static discovery path" not in policy or "Nested 404 route integrity" not in policy or "Collection-control outcome relationship" not in policy or "QR destination and product-evidence boundary" not in policy or "Plant-name and chemical-class boundary" not in policy or "Source-review chronology integrity" not in policy or "Named-product research boundary" not in policy or "External-source transport and relationship integrity" not in policy or "Behavior-change content boundary" not in policy or "Dated source-review freshness gate" not in policy or "Machine-readable coverage and link inventory" not in policy or "content-inventory.json" not in policy or "Emergency-readiness and first-visit boundaries" not in policy or "Live legacy-sitemap parity" not in policy or "Water-activity and retail-form boundaries" not in policy or "Canonical-host fallback" not in policy or "Fast-acting edible claim boundaries" not in policy or "Home-grow system comparison boundaries" not in policy or "Tool and calculator boundaries" not in policy or "Kidney-health evidence boundaries" not in policy or "Heated concentrate hardware boundaries" not in policy or "Rental-housing documentation boundaries" not in policy or "Menopause evidence boundaries" not in policy or "Vape end-of-life and conversion boundaries" not in policy or "Daily discovery integration integrity" not in policy or "Mood-disorder evidence and crisis boundaries" not in policy or "Home-grow enclosure and commercial boundaries" not in policy or "Digestive-symptom and prescription-product boundaries" not in policy or "Cold-weather storage and device boundaries" not in policy or "HTTPS transport fallback" not in policy or "Between-cycle cultivation sanitation" not in policy or "Versioned interactive assets" not in policy or "CoA revision, retest and remediation boundaries" not in policy or "Kitchen temperature-measurement boundaries" not in policy or "Public discovery-diagnostic boundary" not in policy or "November 30, 2026" not in policy:
            failures.append("Editorial policy is missing the current link and collection-date integrity standards")
        verify_live_source = (REPOSITORY / "tools/verify_live.py").read_text(encoding="utf-8")
        for marker in ("index.php?xml_sitemap=params=", "live legacy sitemap endpoint", "live legacy sitemap parity", "sitemap-index.xml", "sitemap index: live payload"):
            if marker not in verify_live_source:
                failures.append(f"Live deployment gate is missing legacy-sitemap marker: {marker}")
        sample_search = (ROOT / "guides/cannabis-moving-day-relocation-checklist/index.html").read_text(encoding="utf-8")
        for marker in ('aria-labelledby="site-search-title"', 'aria-describedby="site-search-help"', 'id="site-search-title"', 'id="site-search-help"'):
            if marker not in sample_search:
                failures.append(f"Site-search dialog is missing accessible naming marker: {marker}")
        for marker in ("mobileNav.hidden = true", "mobileNav.hidden = !opening", "Close menu", "event.key === 'Escape'", "restoreFocus: true"):
            if marker not in app:
                failures.append(f"Mobile-navigation script is missing state-integrity marker: {marker}")
        sample_header = (ROOT / "guides/cannabis-caregiving-sober-adult-handoff-plan/index.html").read_text(encoding="utf-8")
        if 'data-mobile-nav aria-label="Mobile navigation" hidden' not in sample_header:
            failures.append("Mobile navigation is not natively hidden in the initial document")
        deployed_css = (ROOT / "assets/css/styles.css").read_text(encoding="utf-8")
        for marker in ("@media (forced-colors:active)", "CanvasText", "HighlightText", 'button[aria-pressed="true"]', ":focus-visible"):
            if marker not in deployed_css:
                failures.append(f"Forced-color interface support is missing stylesheet marker: {marker}")
        if "@import" in deployed_css:
            failures.append("Production styles.css still contains a render-blocking CSS import")
        split_css = sorted((ROOT / "assets/css").glob("styles-*.css"))
        if split_css:
            failures.append("Production still contains split stylesheets: " + ", ".join(path.name for path in split_css))
        alcohol = (ROOT / "guides/cannabis-and-alcohol-mixing-risks/index.html").read_text(encoding="utf-8")
        for marker in ("Build the two-substance handoff record", "NIAAA: Alcohol Overdose", 'class="note-template"', "No reliable sober shortcut"):
            if marker not in alcohol: failures.append(f"Alcohol safety guide is missing authority marker: {marker}")
        grow_light = (ROOT / "gear/indoor-cannabis-grow-light-buying-cost-planner/index.html").read_text(encoding="utf-8")
        for marker in ("data-grow-light-comparison", "data-grow-price", "data-grow-electricity", "data-grow-total", "2,176.80"):
            if marker not in grow_light: failures.append(f"Grow-light comparison is missing calculator marker: {marker}")
        vape = (ROOT / "guides/vapes/index.html").read_text(encoding="utf-8")
        for marker in ("oil plus hardware", "Archived EVALI Investigation", "Keep one vape product-and-device record", "cannabis-vape-battery-cartridge-disposal-guide/"):
            if marker not in vape: failures.append(f"Expanded vape guide is missing marker: {marker}")
        returns = (ROOT / "gear/cannabis-accessory-return-warranty-recall-guide/index.html").read_text(encoding="utf-8")
        for marker in ("data-return-deadline", "data-return-purchase", "data-return-end", "FTC: Warranties", "SaferProducts.gov", "November 12, 2026"):
            if marker not in returns: failures.append(f"Accessory return guide is missing marker: {marker}")
        for marker in ("bbm-saved-reading-v1", "renderSaved", "resultMeta", "item.updatedLabel", "[data-saved-clear]", "data-saved-copy", "data-saved-remove", "data-copy-citation", "Article citation copied.", "data-copy-checklists", "Article checklists copied", "data-paper-comparison", "renderPaperComparison", "data-paper-unit", "data-lockbox-comparison", "renderLockboxComparison", "data-lock-fit", "data-lock-unit-cost", "data-stash-jar-planner", "renderStashJar", "data-jar-working", "data-jar-total", "data-loyalty-value", "renderLoyaltyValue", "data-loyalty-net", "data-loyalty-break-even", "data-tray-comparison", "renderTrayComparison", "data-tray-task-fit", "data-tray-store-fit", "data-tray-unit-cost", "data-humidity-comparison", "renderHumidityComparison", "data-humidity-first", "data-humidity-total", "data-scale-check", "renderScaleCheck", "data-scale-tolerance-result", "data-cleaning-cost", "renderCleaningCost", "data-cleaning-cycle", "data-grow-light-comparison", "renderGrowComparison", "data-grow-electricity", "data-grow-total", "data-preroll-planner", "renderPreroll", "data-glossary", "renderGlossary", "data-site-index-filter", "renderSiteIndex", "data-site-index-group-count", "setActiveToggle", "data-package-comparison", "renderComparison", "data-edible-math", "renderEdibleMath", "data-vaporizer-cost", "renderVaporizerCost", "data-grinder-cost", "renderGrinderCost", "data-air-cleaner-planner", "renderAirCleaner", "data-air-needed", "data-gear-cost-comparison", "renderGearCostComparison", "data-gear-per-use", "data-return-deadline", "renderReturnDeadline", "addMonthsClamped", "data-cbg-evidence", "renderCbgEvidence", "data-cbg-layer", "routes.mental", "routes.compare"):
            if marker not in app: failures.append(f"Site JavaScript is missing saved-reading or calculator marker: {marker}")
        if '"url":"/updates/"' not in search_raw:
            failures.append("Search index is missing publication updates")
        if '"url":"/site-index/"' not in search_raw:
            failures.append("Search index is missing the complete site index")
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        if "https://bigbudman.com/sitemap.xml" not in robots or "https://bigbudman.com/sitemap-index.xml" not in robots or "https://bigbudman.com/site-index/" not in robots or "https://bigbudman.com/content-inventory.json" not in robots or "https://bigbudman.com/updates/" not in robots:
            failures.append("robots.txt does not expose all crawl-discovery surfaces")
        if (ROOT / "index.php").read_text(encoding="utf-8") != (ROOT / "sitemap.xml").read_text(encoding="utf-8"):
            failures.append("Legacy Search Console sitemap endpoint does not mirror the canonical sitemap")
        if "site-index/" not in home:
            failures.append("Footer does not link to the complete site index")
        if "updates/" not in home or "feed.xml" not in home:
            failures.append("Footer does not link to publication updates and the Atom feed")
        atom = ET.parse(ROOT / "feed.xml").getroot()
        atom_ns = {"a":"http://www.w3.org/2005/Atom"}
        if atom.findtext("a:author/a:name", namespaces=atom_ns) != "Big Bud Man Editorial Team":
            failures.append("Atom feed is missing the editorial author name")
        if atom.findtext("a:author/a:uri", namespaces=atom_ns) != "https://bigbudman.com/about/":
            failures.append("Atom feed is missing the canonical editorial author URI")
        feed_links = {(link.get("rel", "alternate"), link.get("href")) for link in atom.findall("a:link", atom_ns)}
        if ("self", "https://bigbudman.com/feed.xml") not in feed_links or ("alternate", "https://bigbudman.com/") not in feed_links:
            failures.append("Atom feed is missing its canonical self or site link")
        entries = atom.findall("a:entry", atom_ns)
        if not entries or len(entries) > 30:
            failures.append(f"Atom feed has an invalid entry count: {len(entries)}")
        entry_dates = [entry.findtext("a:updated", namespaces=atom_ns) for entry in entries]
        if atom.findtext("a:updated", namespaces=atom_ns) != max(entry_dates):
            failures.append("Atom feed timestamp does not match its newest entry")
        for entry in entries:
            required = ("title", "id", "updated", "published", "summary")
            if any(not entry.findtext(f"a:{name}", namespaces=atom_ns) for name in required):
                failures.append("Atom feed contains an entry missing required publication metadata")
                break
            link = entry.find("a:link", atom_ns)
            if link is None or not (link.get("href") or "").startswith("https://bigbudman.com/"):
                failures.append("Atom feed contains an entry without a canonical Big Bud Man link")
                break
    except Exception as exc:
        failures.append(f"Invalid discovery surfaces: {exc}")

    if failures:
        print("STATIC SITE AUDIT: FAIL")
        for failure in failures: print(" -", failure)
        return 1
    print(f"STATIC SITE AUDIT: PASS — {len(html_files)} pages, {len(titles)} unique titles, 50 state law guides, and all local references valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
