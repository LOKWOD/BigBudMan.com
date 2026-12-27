"""Regression tests for release coverage and HTML parity."""
import tempfile
import unittest
from pathlib import Path

from verify_live import release_pages, verify_page_body


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        self.url = "https://bigbudman.com/guides/a/"
        self.date = "2026-12-27"
        self.sitemap_dates = {self.url: self.date}
        self.manifest = {
            "pages": [],
            "improved_pages": [{"url": self.url}],
            "freshness_surfaces": {self.url: self.date},
        }

    def test_includes_an_existing_improved_page(self):
        self.assertEqual(release_pages(self.manifest, self.sitemap_dates)[self.url][0], "/guides/a/")

    def test_rejects_missing_improved_page_coverage(self):
        self.manifest["freshness_surfaces"].clear()
        with self.assertRaisesRegex(RuntimeError, "missing from the live release check"):
            release_pages(self.manifest, self.sitemap_dates)

    def test_rejects_stale_sitemap_date(self):
        with self.assertRaisesRegex(RuntimeError, "does not match the live sitemap"):
            release_pages(self.manifest, {self.url: "2026-12-26"})

    def test_supporting_page_keeps_prior_date(self):
        supporting = "https://bigbudman.com/guides/b/"
        self.manifest["supporting_surfaces"] = {supporting: "2026-12-14"}
        paths = release_pages(self.manifest, self.sitemap_dates | {supporting: "2026-12-14"})
        self.assertEqual(paths[supporting][2], "2026-12-14")

    def test_rejects_noncanonical_paths(self):
        url = "https://other.example/guides/a/"
        self.manifest["improved_pages"].clear()
        self.manifest["freshness_surfaces"] = {url: self.date}
        with self.assertRaisesRegex(RuntimeError, "canonical directory URL"):
            release_pages(self.manifest, {url: self.date})

    def test_rejects_stale_body_even_with_same_canonical_and_date(self):
        markup = f'<link rel="canonical" href="{self.url}"><time>{self.date}</time><p>'
        with tempfile.TemporaryDirectory() as directory:
            local = Path(directory) / "index.html"
            local.write_bytes((markup + "Updated guide</p>").encode())
            with self.assertRaisesRegex(RuntimeError, "differs from the audited release"):
                verify_page_body((markup + "Old guide</p>").encode(), local, self.url)
            self.assertEqual(verify_page_body(local.read_bytes(), local, self.url), markup + "Updated guide</p>")
