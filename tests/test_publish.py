#!/usr/bin/env python3
"""Automated tests for Marin Learn v1 publishing and catalog generation."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest
from urllib.parse import parse_qs
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import publish

class PublishTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.out_dir = pathlib.Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_publish_valid_fixture(self) -> None:
        fixture = ROOT / "tests" / "fixtures" / "reference-package" / "marinos-foundations.zip"
        self.assertTrue(fixture.is_file(), "Reference fixture must exist")
        item = publish.publish_package(fixture, self.out_dir)
        self.assertEqual(item["identifier"], "marinos-foundations")
        self.assertEqual(item["name"], "MarinOS 101")
        self.assertEqual(item["resourceCounts"]["materials"], 1)
        self.assertTrue((self.out_dir / "learning" / "marinos-foundations" / "learning.json").is_file())
        self.assertTrue((self.out_dir / "learning" / "marinos-foundations" / "content" / "what-is-marinos.md").is_file())

    def test_reject_unpublished_status(self) -> None:
        fixture = ROOT / "tests" / "fixtures" / "reference-package" / "marinos-foundations.zip"
        with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp:
            tmp_path = pathlib.Path(tmp.name)

        try:
            with zipfile.ZipFile(fixture, "r") as zf_in:
                with zipfile.ZipFile(tmp_path, "w") as zf_out:
                    for item in zf_in.infolist():
                        data = zf_in.read(item.filename)
                        if item.filename == "learning.json":
                            j = json.loads(data.decode("utf-8"))
                            for obj in j["@graph"]:
                                if publish.has_type(obj, "LearningSet"):
                                    obj["creativeWorkStatus"] = "draft"
                            data = json.dumps(j).encode("utf-8")
                        zf_out.writestr(item.filename, data)

            with self.assertRaises(SystemExit):
                publish.publish_package(tmp_path, self.out_dir)
        finally:
            if tmp_path.exists():
                tmp_path.unlink()

class SearchIndexTests(unittest.TestCase):
    """search-index.json, the list MarinOS search reads. check_published.py checks that it is current."""

    def test_every_course_part_and_key_term_is_listed_and_opens(self) -> None:
        index = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
        entries = index["entries"]
        self.assertEqual(index["base"], "https://marincountygov.github.io/marin-learn/")
        self.assertTrue(all(e["k"] and e["n"] and e["h"] for e in entries))
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["items"]
        for item in catalog:
            mine = [e for e in entries if parse_qs(e["h"].split("#")[0][1:])["set"] == [item["identifier"]]]
            kinds = [e["k"] for e in mine]
            counts = item["resourceCounts"]
            self.assertEqual(kinds.count("Course"), 1)
            self.assertEqual(kinds.count("Notes"), counts["notes"] + counts["materials"])
            self.assertEqual(kinds.count("Slides"), counts["presentations"])
            self.assertEqual(kinds.count("Quiz"), counts["assessments"])
            graph = json.loads((ROOT / item["graphUrl"]).read_text(encoding="utf-8"))["@graph"]
            terms = [t["term"] for o in graph if o.get("marin:sectionType") == "keyTerms" for t in o["marin:items"]]
            self.assertEqual([e["n"] for e in mine if e["k"] == "Key term"], terms)
            known = {o.get("identifier") for o in graph}
            for entry in mine:
                for resource in parse_qs(entry["h"].split("#")[0][1:]).get("resource", []):
                    self.assertIn(resource, known)

if __name__ == "__main__":
    unittest.main()
