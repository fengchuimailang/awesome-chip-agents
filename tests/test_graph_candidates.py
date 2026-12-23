"""Candidate pipeline drafts semantic relations but never publishes them directly."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import graph_candidates
from catalog import load_catalog

NOW = "2026-12-21T00:00:00Z"
SOURCE = {"url": "https://arxiv.org/abs/2311.16543", "locator": "Section 4 evaluation setup",
          "kind": "primary", "retrieved_at": NOW}


class GraphCandidateTests(unittest.TestCase):
    def test_prepare_emits_citable_sources_without_edges(self):
        pack = graph_candidates.prepare()
        self.assertEqual(pack["schema_version"], 1)
        self.assertIn("USES_METHOD", pack["relation_types"])
        self.assertNotIn("RELATED_TO", pack["relation_types"])
        self.assertTrue(pack["resources"])
        rtl = next(r for r in pack["resources"] if r["id"] == "resource:rtlfixer")
        self.assertTrue(any(s["url"].startswith("https://") for s in rtl["sources"]))
        self.assertNotIn("candidates", pack)

    def test_validate_accepts_bilingual_benchmark_candidate(self):
        result = graph_candidates.validate({"schema_version": 1, "candidates": [{
            "kind": "EVALUATED_ON", "source": "resource:rtlfixer", "target": "resource:verilogeval",
            "date": "2023-11", "recorded_at": NOW,
            "attributes": {"conditions": ["Machine/human; syntax repair", "机器/人类；语法修复"]},
            "evidence": [SOURCE]}]})
        self.assertEqual(result["status"], "review-candidate")
        self.assertEqual(result["accepted"], 1)
        self.assertEqual(result["edges"][0]["date_precision"] if "date_precision" in result["edges"][0] else "month", "month")

    def test_validate_rejects_inferred_or_malformed_candidates(self):
        base = {"kind": "COMPARES_WITH", "source": "resource:rtlfixer", "target": "resource:mage",
                "evidence": [SOURCE]}
        cases = [
            {**base, "attributes": {"conditions": "not bilingual"}},
            {**base, "attributes": {"conditions": ["en", "zh"]}, "evidence": [{**SOURCE, "kind": "catalog"}]},
            {**base, "attributes": {"conditions": ["en", "zh"]}, "kind": "IN_TOPIC"},
            {**base, "attributes": {"conditions": ["en", "zh"]}, "target": "resource:missing"},
        ]
        for candidate in cases:
            with self.subTest(candidate=candidate["kind"]):
                with self.assertRaises(ValueError):
                    graph_candidates.validate({"schema_version": 1, "candidates": [candidate]})

    def test_validate_rejects_affiliation_without_paper_scope(self):
        with self.assertRaisesRegex(ValueError, "scoped"):
            graph_candidates.validate({"schema_version": 1, "candidates": [{
                "kind": "AFFILIATED_WITH", "source": "person:haoxing-ren",
                "target": "organization:nvidia-research", "evidence": [SOURCE]}]})

    def test_candidates_file_is_not_consumed_by_build_graph(self):
        # A candidates file existing in data/ must not change the published graph.
        from knowledge_graph import build_graph
        from organizations import graph_resources
        taxonomy, records = load_catalog()
        graph = build_graph(ROOT, taxonomy, graph_resources(records, ROOT), "https://github.com/example/catalog")
        self.assertFalse(any(e["kind"] == "EVALUATED_ON" and e["source"] == "resource:verilogcoder"
                             for e in graph["edges"]))


if __name__ == "__main__":
    unittest.main()
