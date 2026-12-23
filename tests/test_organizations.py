"""Organization cards aggregate recorded graph evidence without inventing identities."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import organizations
from knowledge_graph import build_graph

NOW = "2026-12-21T00:00:00Z"
SOURCE = [{"url": "https://api.github.com/repos/example/repo", "locator": "owner.id / owner.login / owner.type",
           "kind": "primary", "retrieved_at": NOW}]
PAPER = [{"url": "https://example.org/paper", "locator": "Author block", "kind": "primary", "retrieved_at": NOW}]


class OrganizationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "data").mkdir()
        self.taxonomy = {"directions": {"rtl": ["RTL", "RTL"]}, "tags": {}, "types": {"paper": ["Paper", "论文"]}}
        self.resources = [{"id": rid, "name": rid.upper(), "title": rid, "date": "2026", "date_basis": "year-only",
                           "path": "resources/rtl/" + rid + ".md", "summary": [rid, rid], "types": ["paper"],
                           "direction": "rtl", "also_in": [], "related": [],
                           "links": [{"url": "https://github.com/Example/Repo" if rid == "a" else "https://github.com/example/repo"}],
                           "repositories": [{"name": "Example/Repo" if rid == "a" else "example/repo"}]}
                          for rid in ("a", "b")]
        for rid in ("a", "b"):
            path = self.root / "resources/rtl" / (rid + ".md")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# " + rid + "\n")
        org = {"id": "organization:github:1", "kind": "organization", "label": ["example-org", "example-org"],
               "recorded_at": NOW, "attributes": {"github": "example-org", "url": "https://github.com/example-org",
                                                  "organization_kind": "github-organization"}, "evidence": SOURCE}
        owned = {"kind": "OWNED_BY", "source": "repository:example/repo", "target": org["id"], "evidence": SOURCE}
        (self.root / "data/graph-sources.json").write_text(json.dumps({"schema_version": 1, "snapshots": {
            "owner:example/repo": {"url": "https://api.github.com/repos/example/repo", "retrieved_at": NOW,
                                   "nodes": [org], "edges": [owned]}}}))
        person = {"id": "person:a:abc", "kind": "person", "label": ["A, Author", "A, Author"], "evidence": PAPER}
        affiliation = {"kind": "AFFILIATED_WITH", "source": person["id"], "target": org["id"],
                       "attributes": {"resource": "resource:a"}, "evidence": PAPER}
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(
            {"schema_version": 1, "nodes": [person], "edges": [affiliation]}))

    def graph(self):
        return build_graph(self.root, self.taxonomy, self.resources, "https://github.com/example/catalog")

    def test_cards_aggregate_repositories_resources_and_paper_scoped_affiliations(self):
        cards = organizations.organization_facts(self.graph())
        self.assertEqual(len(cards), 1)
        card = cards[0]
        self.assertEqual(card["slug"], "example-org")
        self.assertEqual(card["github"], "example-org")
        self.assertEqual([repo["name"] for repo in card["repositories"]], ["Example/Repo"])
        self.assertEqual(card["repositories"][0]["resources"], ["a", "b"])
        self.assertEqual(card["resources"], ["a", "b"])
        self.assertEqual(card["persons"][0]["label"], ["A, Author", "A, Author"])
        self.assertEqual(card["persons"][0]["resource"], "a")

    def test_reviewed_alignment_merges_github_account_into_named_institution(self):
        supplement = json.loads((self.root / "data/knowledge-graph.json").read_text())
        institution = {"id": "organization:lab", "kind": "organization", "label": ["Lab", "实验室"],
                       "attributes": {"organization_kind": "research-lab"}, "evidence": PAPER}
        supplement["nodes"].append(institution)
        supplement["edges"].append({"kind": "ORGANIZATION_SAME_AS", "source": "organization:lab",
                                    "target": "organization:github:1", "attributes": {"basis": "official-list"},
                                    "evidence": SOURCE})
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(supplement))
        cards = organizations.organization_facts(self.graph())
        self.assertEqual(len(cards), 1)
        card = cards[0]
        self.assertEqual(card["id"], "organization:lab")
        self.assertEqual(card["label"], ["Lab", "实验室"])
        self.assertEqual(card["organization_kind"], "research-lab")
        self.assertEqual(card["github"], "example-org")
        self.assertEqual([r["name"] for r in card["repositories"]], ["Example/Repo"])
        self.assertEqual(card["resources"], ["a", "b"])
        self.assertTrue(all(any(item["kind"] == "primary" for item in p["evidence"])
                            for p in [{"evidence": card["evidence"]}] + card["persons"]))

    def test_alignment_requires_a_basis(self):
        supplement = json.loads((self.root / "data/knowledge-graph.json").read_text())
        institution = {"id": "organization:lab", "kind": "organization", "label": ["Lab", "实验室"], "evidence": PAPER}
        supplement["nodes"].append(institution)
        supplement["edges"].append({"kind": "ORGANIZATION_SAME_AS", "source": "organization:lab",
                                    "target": "organization:github:1", "evidence": SOURCE})
        (self.root / "data/knowledge-graph.json").write_text(json.dumps(supplement))
        with self.assertRaisesRegex(ValueError, "basis"):
            self.graph()

    def test_personal_account_never_becomes_an_organization_card(self):
        (self.root / "data/graph-sources.json").write_text(json.dumps({"schema_version": 1, "snapshots": {
            "owner:example/repo": {"url": "https://api.github.com/repos/example/repo", "retrieved_at": NOW,
                                   "nodes": [], "edges": []}}}))
        (self.root / "data/knowledge-graph.json").write_text(json.dumps({"schema_version": 1, "nodes": [], "edges": []}))
        self.assertEqual(organizations.organization_facts(self.graph()), [])

    def test_render_produces_bilingual_index_and_cards_with_resolving_links(self):
        outputs = organizations.render_organizations(self.taxonomy, self.records(), self.root)
        index = outputs[self.root / "resources/organizations/README.md"]
        index_zh = outputs[self.root / "resources/organizations/README_zh.md"]
        self.assertIn("[example-org](example-org.md)", index)
        self.assertIn("example-org.md", index_zh)
        card = outputs[self.root / "resources/organizations/example-org.md"]
        self.assertIn("# example-org / example-org", card)
        self.assertIn("../rtl/a.md", card)
        self.assertIn("../rtl/b.md", card)
        self.assertIn("A, Author", card)
        self.assertIn("Paper-scoped affiliations", card)
        for path, content in outputs.items():
            self.assertTrue(content.startswith("<!-- Generated by scripts/catalog.py"))
        for rid in ("a", "b"):
            self.assertTrue((self.root / "resources/organizations" / ("../rtl/" + rid + ".md")).resolve().exists())

    def records(self):
        return [{"meta": {**resource, "tags": [], "date_basis": resource["date_basis"]},
                 "path": self.root / resource["path"], "body": ""} for resource in self.resources]


if __name__ == "__main__":
    unittest.main()
