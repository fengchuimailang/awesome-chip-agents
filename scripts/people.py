"""Derive evidence-backed person cards from reviewed identity mappings (stdlib only).

A person card exists only for a canonical person entity linked by SAME_AS to
paper-scoped author nodes. Same-name authors stay separate until a reviewed
identity mapping with primary evidence exists; collective authors are not people.
"""

import re
from pathlib import Path

from knowledge_graph import build_graph
from organizations import graph_resources

BASIS = {
    "orcid-work-match": ["ORCID work match", "ORCID 作品匹配"],
    "editorial-approved-name-affiliation": ["Editorial approval (name + affiliation)", "编辑认可（同名 + 机构）"],
}


def basis_label(value):
    return BASIS.get(value, [value or "Reviewed mapping", value or "经过审阅的映射"])


def slug_base(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "person"


def unique_slug(base, used):
    unique, suffix = base, 2
    while unique in used:
        unique, suffix = f"{base}-{suffix}", suffix + 1
    used.add(unique)
    return unique


def person_facts(graph):
    """Build person cards from recorded graph relations.

    Two tiers, both evidence-backed and never name-merged:
      * canonical cards - reviewed identities aggregated through SAME_AS mappings;
      * signature cards - one paper-scoped author node, scoped to a single paper,
        aggregated through its AUTHOR_OF edge (primary evidence). A recurring
        romanized name stays as several separate signature cards until a reviewed
        identity mapping exists.
    """
    nodes = {node["id"]: node for node in graph["nodes"]}
    same_as, author_of, affiliated, author_evidence = {}, {}, {}, {}
    for edge in graph["edges"]:
        kind, source, target = edge["kind"], edge["source"], edge["target"]
        if kind == "SAME_AS":
            same_as.setdefault(source, []).append(
                {"target": target, "basis": edge["attributes"].get("basis"), "evidence": edge["evidence"]})
        elif kind == "AUTHOR_OF":
            author_of.setdefault(source, set()).add(target.removeprefix("resource:"))
            author_evidence.setdefault(source, []).extend(edge["evidence"])
        elif kind == "AFFILIATED_WITH":
            affiliated.setdefault(source, []).append(
                {"organization": target, "resource": edge["attributes"].get("resource", "").removeprefix("resource:"),
                 "evidence": edge["evidence"]})
    consumed = {mapping["target"] for mappings in same_as.values() for mapping in mappings}
    cards, used = [], set()

    # Tier 1: reviewed canonical identities.
    for node in graph["nodes"]:
        if node["kind"] != "person" or node["id"] not in same_as:
            continue
        unique = unique_slug(slug_base(node["id"].removeprefix("person:")), used)
        aliases, resources, affiliations = [], set(), {}
        for mapping in sorted(same_as[node["id"]], key=lambda m: m["target"]):
            alias = nodes[mapping["target"]]
            aliases.append({"id": alias["id"], "label": alias["label"],
                            "resource_scope": alias["attributes"].get("identity_scope", "").removeprefix("resource:"),
                            "basis": mapping["basis"], "evidence": mapping["evidence"]})
            resources.update(author_of.get(alias["id"], set()))
            for aff in affiliated.get(alias["id"], []):
                org = nodes[aff["organization"]]
                affiliations[(aff["organization"], aff["resource"])] = {
                    "organization": aff["organization"], "org_label": org["label"],
                    "resource": aff["resource"], "evidence": aff["evidence"]}
        cards.append({
            "id": node["id"], "slug": unique, "label": node["label"], "card_kind": "canonical",
            "orcid": node.get("attributes", {}).get("orcid"),
            "aliases": aliases, "resources": sorted(resources),
            "affiliations": [affiliations[key] for key in sorted(affiliations)],
            "evidence": node["evidence"], "recorded_at": node.get("recorded_at"),
        })

    # Tier 2: paper-scoped signatures not already folded into a reviewed card.
    for node in graph["nodes"]:
        if node["kind"] != "person" or node["id"] in consumed or node["id"] in same_as:
            continue
        attributes = node.get("attributes", {})
        scope = attributes.get("identity_scope", "").removeprefix("resource:")
        if not scope or "resource:" + scope not in nodes:
            continue
        unique = unique_slug(slug_base(node["label"][0]) + "-" + slug_base(scope), used)
        affiliations = []
        for aff in affiliated.get(node["id"], []):
            org = nodes[aff["organization"]]
            affiliations.append({"organization": aff["organization"], "org_label": org["label"],
                                 "resource": aff["resource"], "evidence": aff["evidence"]})
        evidence, seen = [], set()
        for source in list(node.get("evidence", [])) + list(author_evidence.get(node["id"], [])):
            key = (source.get("url"), source.get("locator"))
            if key not in seen:
                seen.add(key)
                evidence.append(source)
        cards.append({
            "id": node["id"], "slug": unique, "label": node["label"], "card_kind": "signature",
            "orcid": None, "aliases": [], "resources": sorted(author_of.get(node["id"], {scope})),
            "affiliations": affiliations, "evidence": evidence, "recorded_at": node.get("recorded_at"),
            "scope": scope, "author_position": attributes.get("author_position"),
            "listed_authors": attributes.get("listed_authors"),
        })
    cards.sort(key=lambda card: (card["card_kind"] != "canonical", card["label"][0].lower(), card["slug"]))
    return cards


def render_people(taxonomy, records, root, repository=""):
    """Render the bilingual person index and one card per canonical person or paper signature."""
    root = Path(root)
    graph = build_graph(root, taxonomy, graph_resources(records, root), repository)
    cards = person_facts(graph)
    canonical = [card for card in cards if card["card_kind"] == "canonical"]
    signatures = [card for card in cards if card["card_kind"] == "signature"]
    by_id = {record["meta"]["id"]: record["meta"] for record in records}
    generated = "<!-- Generated by scripts/catalog.py; edit resource metadata and descriptions. -->\n\n"
    outputs = {}

    def resource_link(rid):
        meta = by_id[rid]
        return f"[{meta['name']}](../{meta['direction']}/{meta['id']}.md)"

    for lang, filename in [(0, "README.md"), (1, "README_zh.md")]:
        other = "README_zh.md" if not lang else "README.md"
        language = "简体中文" if not lang else "English"
        title = "Person Index" if not lang else "人物索引"
        nav = (f"[{'Home' if not lang else '首页'}](../../{filename}) · [{language}]({other}) · "
               f"[{'Organizations' if not lang else '机构'}](../organizations/{filename})")
        reviewed_intro = (
            "Reviewed identities backed by primary evidence (such as an ORCID record), aggregating multiple paper-scoped author nodes."
            if not lang else
            "经原始证据（如 ORCID 记录）审阅的规范身份，聚合多篇论文隔离的署名节点。")
        signature_intro = (
            "Paper-scoped author signatures, one per paper. These are the romanized names as recorded in each paper's author block; "
            "a recurring name stays as separate cards and does NOT imply one verified person. Not a complete bibliography."
            if not lang else
            "按论文隔离的作者署名，每篇论文一张卡片。姓名沿用论文作者块中的拼音原文；同名署名保持为多张独立卡片，"
            "不代表已核实为同一人。并非完整著作目录。")
        header = ["| " + ("Person | Resources | ORCID" if not lang else "人物 | 资源数 | ORCID") + " |",
                  "| --- | ---: | --- |"]

        def rows_for(group):
            out = list(header)
            for card in group:
                orcid = f"[{card['orcid']}](https://orcid.org/{card['orcid']})" if card["orcid"] else "—"
                out.append(f"| [{card['label'][lang]}]({card['slug']}.md) | {len(card['resources'])} | {orcid} |")
            return out

        parts = [f"# {title}", nav, "",
                 ("## Reviewed identities / 审阅身份" if not lang else "## 审阅身份 / Reviewed identities"),
                 "", reviewed_intro, ""] + rows_for(canonical) + ["",
                 ("## Paper signatures / 论文署名" if not lang else "## 论文署名 / Paper signatures"),
                 "", signature_intro, ""] + rows_for(signatures)
        outputs[root / "resources/people" / filename] = generated + "\n".join(parts) + "\n"

    for card in cards:
        signature = card["card_kind"] == "signature"
        label = card["label"]
        block = [f"# {label[0]} / {label[1]}",
                 "[Person index](README.md) · [人物索引](README_zh.md) · [Home](../../README.md) · [首页](../../README_zh.md)", ""]
        if signature:
            block += ["- **Card type / 卡片类型：** Paper signature (unverified identity) / 论文署名（未核实身份）",
                      f"- **Paper scope / 论文范围：** {resource_link(card['scope'])}"]
            if card.get("author_position"):
                block.append(f"- **Author position / 作者位次：** {card['author_position']} / {card['listed_authors']}")
        if card["orcid"]:
            block.append(f"- **ORCID：** [{card['orcid']}](https://orcid.org/{card['orcid']})")
        if card["recorded_at"]:
            block.append(f"- **Recorded (UTC) / 采集时间：** {card['recorded_at']}")
        block += ["", "## Authored resources / 署名资源", ""]
        block += [f"- {resource_link(rid)}" for rid in card["resources"]] or ["—"]

        if card["aliases"]:
            block += ["", "## Identity mappings / 身份映射", "",
                      "| Paper-scoped author / 论文署名 | Resource / 资源 | Basis / 依据 |", "| --- | --- | --- |"]
            for alias in card["aliases"]:
                scope = resource_link(alias["resource_scope"]) if alias["resource_scope"] else "—"
                basis = basis_label(alias["basis"])
                block.append(f"| {alias['label'][0]} / {alias['label'][1]} | {scope} | {basis[0]} / {basis[1]} |")
        else:
            block += ["", "This is a single paper-scoped signature. Same-name signatures in other papers stay separate unless a "
                      "reviewed identity mapping (with primary evidence) links them into a canonical card.",
                      "", "本卡片为单篇论文隔离的署名。其他论文中的同名署名保持独立，除非有带原始证据的审阅身份映射将其聚合为规范卡片。"]

        block += ["", "## Paper-scoped affiliations / 论文署名机构", ""]
        if card["affiliations"]:
            for aff in card["affiliations"]:
                scope = resource_link(aff["resource"]) if aff["resource"] else "—"
                block.append(f"- {aff['org_label'][0]} / {aff['org_label'][1]} — {scope}")
            block += ["", "Affiliations are scoped to the named paper's author block; they do not establish current employment.",
                      "", "署名关系限定于所标注论文的作者块，不代表当前雇佣关系。"]
        else:
            block.append("No reviewed affiliation recorded. / 暂未记录经过审阅的署名机构关系。")
        block += ["", "## Evidence / 来源依据", ""]
        for source in card["evidence"]:
            retrieved = f" · {source['retrieved_at']}" if source.get("retrieved_at") else ""
            block.append(f"- [{source['url']}]({source['url']}) — {source['locator']} ({source['kind']}{retrieved})")
        block += ["", "Identity mappings are reviewed against primary evidence; same-name authors stay separate until verified. This card is not a complete bibliography.",
                  "", "身份映射经原始证据审阅；同名作者在核实前保持隔离。本卡片并非完整著作目录。"]
        outputs[root / "resources/people" / (card["slug"] + ".md")] = generated + "\n".join(block) + "\n"
    return outputs
