"""Offline catalog and CLI tests."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import oss_picker


class CatalogTests(unittest.TestCase):
    def run_cli(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(oss_picker.main([*args, "--json"]), 0)
        return json.loads(output.getvalue())

    def test_catalog_size_coverage_and_sources(self):
        entries = oss_picker.lookup()
        self.assertGreaterEqual(len(entries), 20)
        self.assertEqual(len({entry.name for entry in entries}), len(entries))
        self.assertEqual({entry.category for entry in entries}, {
            "video-audio", "3d-cad", "scraping-browser", "automation",
            "auth-db", "analytics", "security", "ai-llm",
        })
        self.assertTrue(all("/blob/" in entry.license_url for entry in entries))

    def test_case_insensitive_query_and_category(self):
        result = self.run_cli("--query", "ADOBE PREMIERE", "--category", "Video/Audio")
        self.assertEqual([item["name"] for item in result["results"]], ["Shotcut"])

    def test_permissive_excludes_copyleft(self):
        result = self.run_cli("--category", "analytics", "--permissive-only")
        self.assertEqual({item["name"] for item in result["results"]}, {"Superset", "Umami"})
        self.assertTrue(all(item["permissive"] for item in result["results"]))

    def test_license_note_on_lists_and_no_matches(self):
        categories = self.run_cli("--list-categories")
        missing = self.run_cli("--query", "nonexistent-tool-678")
        self.assertEqual(len(categories["categories"]), 8)
        self.assertEqual(missing["results"], [])
        for result in (categories, missing):
            self.assertTrue(all(license_id in result["license_note"] for license_id in
                                ("MIT", "Apache-2.0", "BSD-3-Clause", "AGPL-3.0", "GPL-3.0")))
