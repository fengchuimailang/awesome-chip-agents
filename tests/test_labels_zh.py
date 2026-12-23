"""Reviewed Chinese display labels override only the zh slot of existing entities."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from knowledge_graph import build_graph, reviewed_labels

NOW = "2026-12-21T00:00:00Z"
SOURCE = [{"url": "https://example.org/paper", "locator": "Official Chinese name", "kind": "primary", "retrieved_at": NOW}]


class ChineseLabelTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "data").mkdir()
        self.taxonomy = {"directions": {"rtl": ["RTL", "RTL"]}}
        self.resources = [{"id": "a", "name": "a", "title": "a", "date": "2026", "date_basis": "year-only",
                           "path": "resources/rtl/a.md", "summary": ["a", "a"], "types": ["paper"],
                           "direction": "rtl", "also_in": [], "related": [], "links": [], "repositories": []}]
        (self.root / "resources/rtl").mkdir(parents=True)
        (self.root / "resources/rtl/a.md").write_text("# a\n")
        self.person = {"id": "person:canonical", "kind": "person", "label": ["Ren, Haoxing", "Ren, Haoxing"],
                       "attributes": {"identity_kind": "canonical"}, "evidence": SOURCE}
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(
            {"schema_version": 1, "nodes": [self.person], "edges": []}))

    def write_labels(self, labels):
        (self.root / "data/labels-zh.json").write_text(json.dumps({"schema_version": 1, "labels": labels}))

    def graph(self):
        return build_graph(self.root, self.taxonomy, self.resources, "https://github.com/example/catalog")

    def test_zh_slot_overridden_with_audit_evidence(self):
        self.write_labels({"person:canonical": {"label": ["Ren, Haoxing", "任昊星"], "evidence": SOURCE}})
        node = next(n for n in self.graph()["nodes"] if n["id"] == "person:canonical")
        self.assertEqual(node["label"], ["Ren, Haoxing", "任昊星"])
        self.assertEqual(node["label_evidence"], SOURCE)
        self.assertEqual(node["evidence"], SOURCE)

    def test_missing_override_file_is_valid(self):
        self.assertEqual(reviewed_labels(self.root), {})
        node = next(n for n in self.graph()["nodes"] if n["id"] == "person:canonical")
        self.assertEqual(node["label"], ["Ren, Haoxing", "Ren, Haoxing"])

    def test_english_slot_drift_is_rejected(self):
        self.write_labels({"person:canonical": {"label": ["Wrong, Name", "任昊星"], "evidence": SOURCE}})
        with self.assertRaisesRegex(ValueError, "English slot drifted"):
            self.graph()

    def test_unknown_target_is_rejected(self):
        self.write_labels({"person:missing": {"label": ["A", "甲"], "evidence": SOURCE}})
        with self.assertRaisesRegex(ValueError, "not a graph entity"):
            self.graph()

    def test_override_requires_primary_evidence_and_bilingual_pair(self):
        self.write_labels({"person:canonical": {"label": ["Ren, Haoxing", "任昊星"], "evidence": [
            {"url": "https://example.org", "locator": "x", "kind": "catalog"}]}})
        with self.assertRaisesRegex(ValueError, "primary"):
            self.graph()
        self.write_labels({"person:canonical": {"label": "任昊星", "evidence": SOURCE}})
        with self.assertRaisesRegex(ValueError, "bilingual pair"):
            self.graph()

    def test_production_labels_are_auditable(self):
        production = reviewed_labels(ROOT)
        self.assertIn("person:haoxing-ren", production)
        self.assertIn("person:wenji-fang", production)
        self.assertIn("organization:nvidia-research", production)
        self.assertEqual(production["person:wenji-fang"]["label"], ["Wenji Fang", "方闻绩"])
        # Signature-node Chinese names collected from the authors' own pages,
        # each with primary evidence and an English slot matching the citation.
        for node_id in ("person:correctrtl:fd7f8d550f95", "person:openllm-rtl:fd7f8d550f95",
                        "person:rtl-benchls:fd7f8d550f95", "person:siliconbench:fd7f8d550f95"):
            self.assertEqual(production[node_id]["label"], ["Liu, Shang", "刘尚"])
        self.assertEqual(production["person:openllm-rtl:eeeacb301114"]["label"], ["Lu, Yao", "陆瑶"])
        for node_id, override in production.items():
            self.assertEqual(len(override["label"]), 2)
            self.assertTrue(any(item["kind"] == "primary" for item in override["evidence"]))


if __name__ == "__main__":
    unittest.main()
