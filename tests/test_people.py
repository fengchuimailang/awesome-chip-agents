"""Person cards require reviewed SAME_AS identity mappings; same-name authors stay separate."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import graph_sources
import people
from knowledge_graph import build_graph

NOW = "2026-12-21T00:00:00Z"
PAPER = [{"url": "https://example.org/paper", "locator": "Author block", "kind": "primary", "retrieved_at": NOW}]
ORCID = [{"url": "https://orcid.org/0000-0003-1028-3860", "locator": "ORCID record and works list", "kind": "primary", "retrieved_at": NOW}]
NAME = "Ren, Haoxing"


class PeopleTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "data").mkdir()
        self.taxonomy = {"directions": {"rtl": ["RTL", "RTL"]}, "tags": {}, "types": {"paper": ["Paper", "论文"]}}
        self.urls = {"a": "https://arxiv.org/abs/2601.00001", "b": "https://arxiv.org/abs/2601.00002"}
        self.resources = [{"id": rid, "name": rid.upper(), "title": rid, "date": "2026", "date_basis": "year-only",
                           "path": "resources/rtl/" + rid + ".md", "summary": [rid, rid], "types": ["paper"],
                           "direction": "rtl", "also_in": [], "related": [],
                           "links": [{"url": self.urls[rid]}], "repositories": []} for rid in ("a", "b")]
        for rid in ("a", "b"):
            path = self.root / "resources/rtl" / (rid + ".md")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# " + rid + "\n")
        snapshots = {}
        self.person_ids = {}
        for rid in ("a", "b"):
            html = '<meta name="citation_author" content="' + NAME + '">'
            facts = graph_sources.author_facts({"id": rid, "date": "2026"}, html, self.urls[rid], NOW)
            snapshots["authors:" + rid] = {"url": self.urls[rid], "retrieved_at": NOW, **facts}
            self.person_ids[rid] = facts["nodes"][0]["id"]
        (self.root / "data/graph-sources.json").write_text(json.dumps({"schema_version": 1, "snapshots": snapshots}))
        canonical = {"id": "person:haoxing-ren", "kind": "person", "label": ["Haoxing Ren", "Haoxing Ren"],
                     "recorded_at": NOW, "attributes": {"identity_kind": "canonical", "orcid": "0000-0003-1028-3860"},
                     "evidence": ORCID}
        org = {"id": "organization:nvidia", "kind": "organization", "label": ["NVIDIA", "NVIDIA"], "evidence": PAPER}
        edges = [{"kind": "SAME_AS", "source": canonical["id"], "target": self.person_ids[rid],
                  "attributes": {"basis": "orcid-work-match"}, "evidence": ORCID} for rid in ("a", "b")]
        edges.append({"kind": "AFFILIATED_WITH", "source": self.person_ids["b"], "target": org["id"],
                      "attributes": {"resource": "resource:b"}, "evidence": PAPER})
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(
            {"schema_version": 1, "nodes": [canonical, org], "edges": edges}))

    def graph(self):
        return build_graph(self.root, self.taxonomy, self.resources, "https://github.com/example/catalog")

    def records(self):
        return [{"meta": resource, "path": self.root / resource["path"], "body": ""} for resource in self.resources]

    def test_cards_aggregate_authored_resources_aliases_and_affiliations(self):
        cards = people.person_facts(self.graph())
        self.assertEqual(len(cards), 1)
        card = cards[0]
        self.assertEqual(card["slug"], "haoxing-ren")
        self.assertEqual(card["orcid"], "0000-0003-1028-3860")
        self.assertEqual(card["resources"], ["a", "b"])
        self.assertEqual(len(card["aliases"]), 2)
        self.assertEqual(card["affiliations"][0]["org_label"], ["NVIDIA", "NVIDIA"])
        self.assertEqual(card["affiliations"][0]["resource"], "b")

    def test_same_name_authors_without_a_reviewed_mapping_stay_separate_signature_cards(self):
        (self.root / "data/knowledge-graph.json").write_text(json.dumps({"schema_version": 1, "nodes": [], "edges": []}))
        cards = people.person_facts(self.graph())
        self.assertEqual(len(cards), 2)
        self.assertTrue(all(card["card_kind"] == "signature" for card in cards))
        self.assertEqual([card["resources"] for card in cards], [["a"], ["b"]])
        self.assertEqual(len({card["slug"] for card in cards}), 2)
        self.assertFalse(any(card["aliases"] for card in cards))

    def test_identity_mapping_must_target_a_paper_scoped_author(self):
        supplement = json.loads((self.root / "data/knowledge-graph.json").read_text())
        supplement["nodes"].append({"id": "person:other-person", "kind": "person", "label": ["Other", "Other"], "evidence": PAPER})
        supplement["edges"][0]["target"] = "person:other-person"
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(supplement))
        with self.assertRaisesRegex(ValueError, "paper-scoped"):
            self.graph()

    def test_render_produces_bilingual_index_and_cards(self):
        outputs = people.render_people(self.taxonomy, self.records(), self.root)
        index = outputs[self.root / "resources/people/README.md"]
        self.assertIn("[Haoxing Ren](haoxing-ren.md)", index)
        self.assertIn("haoxing-ren.md", outputs[self.root / "resources/people/README_zh.md"])
        card = outputs[self.root / "resources/people/haoxing-ren.md"]
        self.assertIn("# Haoxing Ren / Haoxing Ren", card)
        self.assertIn("../rtl/a.md", card)
        self.assertIn("../rtl/b.md", card)
        self.assertIn("ORCID work match", card)
        self.assertIn("0000-0003-1028-3860", card)
        for content in outputs.values():
            self.assertTrue(content.startswith("<!-- Generated by scripts/catalog.py"))


class ProductionPeopleTests(unittest.TestCase):
    """Production person cards must be backed by reviewed SAME_AS mappings."""

    def test_production_cards_are_reviewed_and_aggregated(self):
        from catalog import load_catalog
        from organizations import graph_resources
        taxonomy, records = load_catalog()
        graph = build_graph(ROOT, taxonomy, graph_resources(records, ROOT), "https://github.com/example/catalog")
        cards = {card["id"]: card for card in people.person_facts(graph)}
        self.assertGreaterEqual(len(cards), 4)
        zh = json.loads((ROOT / "data/labels-zh.json").read_text())["labels"]
        fang = cards["person:wenji-fang"]
        self.assertEqual(len(fang["aliases"]), 5)
        self.assertEqual(set(fang["resources"]),
                         {"assertllm-agent", "leanhardware", "openllm-rtl", "rtl-benchls", "siliconbench"})
        self.assertEqual(zh["person:wenji-fang"]["label"], ["Wenji Fang", "方闻绩"])
        # Western names carry no reviewed Chinese label; both slots stay English.
        for pid in ("person:haoxing-ren", "person:felix-arnold", "person:ryan-amaudruz", "person:wenji-fang"):
            self.assertIn(pid, cards)
        for card in cards.values():
            self.assertTrue(all(any(ev["kind"] == "primary" for ev in alias["evidence"])
                                for alias in card["aliases"]))
        signatures = [card for card in cards.values() if card["card_kind"] == "signature"]
        self.assertGreater(len(signatures), 200)
        for card in signatures:
            self.assertEqual(card["resources"], [card["scope"]])
            self.assertEqual(card["aliases"], [])
            self.assertTrue(any(ev["kind"] == "primary" for ev in card["evidence"]))
        wang = [card for card in signatures if card["label"][0] == "Wang, Jing"]
        self.assertGreaterEqual(len(wang), 2)
        self.assertEqual(len({card["scope"] for card in wang}), len(wang))


if __name__ == "__main__":
    unittest.main()
