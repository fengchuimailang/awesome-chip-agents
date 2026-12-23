"""Semantic-relation candidate pipeline: prepare evidence inputs, validate reviewed drafts.

The graph never publishes inferred facts directly. This script produces an input
pack for an LLM or human reviewer to draft relations, and validates a candidates
file against the same schema as knowledge-graph.json. A validated candidate is
still only a draft: a reviewer must copy it into data/knowledge-graph.json, where
build_graph enforces primary evidence, endpoint types and bilingual conditions.

    python3 scripts/graph_candidates.py prepare --output /tmp/graph-input.json
    python3 scripts/graph_candidates.py validate --input /tmp/graph-candidates.json
"""

import argparse
import json
import re
from pathlib import Path

from catalog import ROOT, load_catalog, repositories
from knowledge_graph import RELATIONS, evidence as validate_evidence, precision, timestamp

# Semantic relations a reviewer may add. Structural links (IN_TOPIC,
# HAS_REPOSITORY, RELATED_TO) come from canonical metadata and are not candidates.
SEMANTIC = ("USES_METHOD", "EXTENDS", "EVALUATED_ON", "COMPARES_WITH", "AFFILIATED_WITH")


def primary_links(meta):
    """Return the HTTPS primary sources a reviewer can cite for a relation."""
    out = []
    for link in meta["links"]:
        if link["url"].startswith("https://"):
            out.append({"url": link["url"], "kind": link["kind"]})
    for repo in repositories(meta):
        out.append({"url": "https://github.com/" + repo, "kind": "repository"})
    return out


def prepare(root=ROOT):
    """Build a compact input pack: one entry per resource with citable sources."""
    taxonomy, records = load_catalog(root)
    items = []
    for record in records:
        meta = record["meta"]
        items.append({
            "id": "resource:" + meta["id"],
            "title": meta["title"],
            "summary": meta["summary"],
            "date": meta["date"],
            "direction": meta["direction"],
            "types": meta["types"],
            "sources": primary_links(meta),
        })
    return {
        "schema_version": 1,
        "purpose": "Draft semantic relations with a precise source locator. Return a validate-format candidates file; never publish inferred facts directly.",
        "relation_types": list(SEMANTIC),
        "rules": {
            "evidence": "Each relation needs a primary source with an HTTP(S) url and a precise locator (section, table, author block); 'Abstract' alone is not a locator.",
            "AFFILIATED_WITH": "Requires attributes.resource naming the specific resource:<id> whose author block carries the affiliation.",
            "EVALUATED_ON": "Target must be a benchmark/dataset resource and attributes.conditions must be a bilingual [en, zh] pair.",
            "COMPARES_WITH": "attributes.conditions must be a bilingual [en, zh] pair; no unconditional superiority claim.",
            "date": "Use null unless a source supports a date; record precision is derived automatically. Do not infer the adoption/event date from a revision.",
        },
        "resources": items,
    }


def validate(payload, root=ROOT):
    """Validate a candidates file and return the edges allowed to be reviewed in.

    This mirrors build_graph's relation checks without adding nodes, so a bad
    candidate fails early with a clear message instead of polluting the graph.
    """
    if payload.get("schema_version") != 1:
        raise ValueError("Unsupported candidates schema")
    taxonomy, records = load_catalog(root)
    # Load canonical + reviewed entities to resolve non-resource endpoints.
    from knowledge_graph import build_graph
    graph = build_graph(root, taxonomy, [
        {**record["meta"], "path": record["path"].relative_to(root).as_posix(),
         "repositories": [{"name": repo} for repo in repositories(record["meta"])]}
        for record in records], "https://github.com/example/catalog")
    node_ids = {node["id"]: node for node in graph["nodes"]}

    candidates = payload.get("candidates", [])
    if not isinstance(candidates, list):
        raise ValueError("Candidates must be a list")
    accepted = []
    for edge in candidates:
        kind, source, target = edge.get("kind"), edge.get("source"), edge.get("target")
        if kind not in SEMANTIC:
            raise ValueError("Not a reviewable semantic relation: " + str(kind))
        allowed_source, allowed_target = RELATIONS[kind]
        if source not in node_ids or target not in node_ids or source == target:
            raise ValueError("Unknown or self relation endpoint: " + str(edge))
        if node_ids[source]["kind"] not in allowed_source or node_ids[target]["kind"] not in allowed_target:
            raise ValueError("Invalid relation types: " + kind)
        attrs = edge.get("attributes", {})
        if kind == "AFFILIATED_WITH" and (not attrs.get("resource") or
                                          node_ids.get(attrs["resource"], {}).get("kind") != "resource"):
            raise ValueError("Affiliation must be scoped to a resource: " + str(edge))
        if kind == "EVALUATED_ON" and "benchmark" not in node_ids[target]["attributes"].get("types", []):
            raise ValueError("EVALUATED_ON target must be a benchmark/dataset resource")
        if kind in ("COMPARES_WITH", "EVALUATED_ON"):
            conditions = attrs.get("conditions")
            if not isinstance(conditions, list) or len(conditions) != 2 or not all(isinstance(p, str) and p.strip() for p in conditions):
                raise ValueError("Bilingual conditions required: " + str(edge))
        sources = validate_evidence(edge.get("evidence"))
        if not any(item.get("kind") == "primary" for item in sources):
            raise ValueError("Semantic relation requires primary evidence: " + str(edge))
        date = edge.get("date")
        end_date = edge.get("end_date")
        precision(date)
        if end_date and (not date or len(date) != 10 or len(end_date) != 10 or end_date < date):
            raise ValueError("Bounded relations require ordered exact dates: " + str(edge))
        timestamp(edge.get("recorded_at"))
        accepted.append({
            "kind": kind, "source": source, "target": target,
            "date": date, "end_date": end_date,
            "recorded_at": edge.get("recorded_at"),
            "attributes": attrs, "evidence": sources,
        })
    return {"schema_version": 1, "status": "review-candidate", "accepted": len(accepted), "edges": accepted}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    prepare_cmd = sub.add_parser("prepare", help="Write the relation-drafting input pack")
    prepare_cmd.add_argument("--output", type=Path, required=True)
    validate_cmd = sub.add_parser("validate", help="Validate a reviewed candidates file")
    validate_cmd.add_argument("--input", type=Path, required=True)
    validate_cmd.add_argument("--output", type=Path, help="Optional path for the accepted edges")
    args = parser.parse_args()

    if args.command == "prepare":
        pack = prepare()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n")
        print("Prepared", len(pack["resources"]), "resources for relation drafting")
        return 0

    result = validate(json.loads(args.input.read_text()))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print("Validated", result["accepted"], "candidate relations (review draft, not published)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
