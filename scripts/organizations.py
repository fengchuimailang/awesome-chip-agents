"""Derive evidence-backed organization cards from the progress graph (stdlib only).

Organizations are verified GitHub organization accounts and reviewed institutions
already present in the graph. A card aggregates recorded repositories, the
resources that link them, and paper-scoped affiliations. It never infers a company
or university identity from an account, and never merges same-name people.
"""

import re
from pathlib import Path

from knowledge_graph import build_graph

KINDS = {
    "github-organization": ["GitHub organization", "GitHub 组织账号"],
    "research-lab": ["Research lab", "研究实验室"],
    "company": ["Company", "公司"],
    "university": ["University", "高校"],
    "laboratory": ["Laboratory", "实验室"],
}


def kind_label(value):
    return KINDS.get(value, [value or "Organization", value or "机构"])


def organization_facts(graph):
    """Aggregate organization entities into card data using only recorded edges."""
    nodes = {node["id"]: node for node in graph["nodes"]}
    owned, repo_resources, affiliates = {}, {}, {}
    for edge in graph["edges"]:
        kind, source, target = edge["kind"], edge["source"], edge["target"]
        if kind == "OWNED_BY" and nodes[target]["kind"] == "organization":
            owned.setdefault(target, []).append(source)
        elif kind == "HAS_REPOSITORY":
            repo_resources.setdefault(target, set()).add(source.removeprefix("resource:"))
        elif kind == "AFFILIATED_WITH":
            affiliates.setdefault(target, []).append(
                {"person": source, "resource": edge["attributes"].get("resource", "").removeprefix("resource:"),
                 "evidence": edge["evidence"]})

    # Reviewed organization alignment: one canonical card absorbs the GitHub
    # account's repositories and affiliations. Both evidence sets are retained.
    aligned_into, alignment_evidence = {}, {}
    for edge in graph["edges"]:
        if edge["kind"] != "ORGANIZATION_SAME_AS":
            continue
        a, b = edge["source"], edge["target"]
        # Prefer the reviewed, named institution (non-github) as the canonical card.
        canonical = a if "github:" not in a else b if "github:" not in b else a
        alias = b if canonical == a else a
        aligned_into[alias] = canonical
        owned.setdefault(canonical, []).extend(owned.get(alias, []))
        affiliates.setdefault(canonical, []).extend(affiliates.get(alias, []))
        alignment_evidence.setdefault(canonical, []).extend(edge["evidence"])
        # Preserve the alias account's link and evidence on the canonical card,
        # but keep the reviewed institution's own kind and label.
        alias_node = nodes[alias]
        canonical_attrs = dict(nodes[canonical].get("attributes", {}))
        if alias_node.get("attributes", {}).get("github"):
            for key in ("github", "url"):
                if alias_node["attributes"].get(key) and not canonical_attrs.get(key):
                    canonical_attrs[key] = alias_node["attributes"][key]
        nodes[canonical] = {**nodes[canonical], "attributes": canonical_attrs}
        merged_evidence = nodes[canonical].get("evidence", []) + alias_node.get("evidence", []) + edge["evidence"]
        seen_urls, deduped = set(), []
        for item in merged_evidence:
            key = (item.get("url"), item.get("locator"))
            if key not in seen_urls:
                seen_urls.add(key)
                deduped.append(item)
        nodes[canonical] = {**nodes[canonical], "evidence": deduped}

    cards, used = [], set()
    for node in nodes.values():
        if node["kind"] != "organization" or node["id"] in aligned_into:
            continue
        attributes = node.get("attributes", {})
        github = attributes.get("github")
        base = github or node["id"].removeprefix("organization:")
        slug = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-") or "organization"
        unique, suffix = slug, 2
        while unique in used:
            unique, suffix = f"{slug}-{suffix}", suffix + 1
        used.add(unique)
        repositories, resources = [], set()
        for repo_id in sorted(owned.get(node["id"], [])):
            repo = nodes[repo_id]
            rids = sorted(repo_resources.get(repo_id, set()))
            resources.update(rids)
            repositories.append({"name": repo["label"][0], "url": repo["attributes"].get("url"),
                                 "resources": rids})
        cards.append({
            "id": node["id"], "slug": unique, "label": node["label"],
            "organization_kind": attributes.get("organization_kind"),
            "github": github, "url": attributes.get("url"),
            "repositories": repositories, "resources": sorted(resources),
            "persons": [{"person": p["person"], "label": nodes[p["person"]]["label"],
                         "resource": p["resource"], "evidence": p["evidence"]}
                        for p in sorted(affiliates.get(node["id"], []), key=lambda p: p["person"])],
            "evidence": node["evidence"], "recorded_at": node.get("recorded_at"),
        })
    cards.sort(key=lambda card: card["label"][0].lower())
    return cards


def graph_resources(records, root):
    """Shape canonical records for build_graph without importing the catalog module."""
    from catalog import repositories
    return [{**record["meta"], "path": record["path"].relative_to(root).as_posix(),
             "repositories": [{"name": repo} for repo in repositories(record["meta"])]}
            for record in records]


def render_organizations(taxonomy, records, root, repository=""):
    """Render the bilingual organization index and one card per organization."""
    root = Path(root)
    graph = build_graph(root, taxonomy, graph_resources(records, root), repository)
    cards = organization_facts(graph)
    by_id = {record["meta"]["id"]: record["meta"] for record in records}
    generated = "<!-- Generated by scripts/catalog.py; edit resource metadata and descriptions. -->\n\n"
    outputs = {}

    def resource_link(rid):
        meta = by_id[rid]
        return f"[{meta['name']}](../{meta['direction']}/{meta['id']}.md)"

    for lang, filename in [(0, "README.md"), (1, "README_zh.md")]:
        other = "README_zh.md" if not lang else "README.md"
        language = "简体中文" if not lang else "English"
        title = "Organization Index" if not lang else "机构索引"
        nav = (f"[{'Home' if not lang else '首页'}](../../{filename}) · [{language}]({other}) · "
               f"[{'Tags' if not lang else '标签'}](../tags/{filename}) · "
               f"[{'Benchmarks' if not lang else '基准与数据集'}](../benchmarks/{filename})")
        intro = (
            "Organizations are verified GitHub organization accounts and reviewed institutions from the progress graph. "
            "Each card aggregates recorded repositories, the resources that link them, and paper-scoped affiliations. "
            "An account is not inferred to be a company or university, and absence of a link is not evidence that no relationship exists."
            if not lang else
            "机构来自进展图谱中已核实的 GitHub 组织账号与经过审阅的机构实体。每张卡片聚合已记录的仓库、链接这些仓库的资源，以及限定论文的署名关系。"
            "不据账号推断公司或高校身份；缺少连线不代表不存在关系。")
        rows = ["| " + ("Organization | Kind | Resources" if not lang else "机构 | 类型 | 资源数") + " |",
                "| --- | --- | ---: |"]
        for card in cards:
            rows.append(f"| [{card['label'][lang]}]({card['slug']}.md) | {kind_label(card['organization_kind'])[lang]} | {len(card['resources'])} |")
        outputs[root / "resources/organizations" / filename] = (
            generated + f"# {title}\n\n{nav}\n\n{intro}\n\n" + "\n".join(rows) + "\n")

    for card in cards:
        kind = kind_label(card["organization_kind"])
        block = [f"# {card['label'][0]} / {card['label'][1]}",
                 "[Organization index](README.md) · [机构索引](README_zh.md) · [Home](../../README.md) · [首页](../../README_zh.md)",
                 "", f"- **Kind / 类型：** {kind[0]} / {kind[1]}"]
        if card["github"]:
            block.append(f"- **GitHub：** [{card['github']}]({card['url']})")
        if card["recorded_at"]:
            block.append(f"- **Recorded (UTC) / 采集时间：** {card['recorded_at']}")
        block += ["", "## Repositories and resources / 仓库与资源", ""]
        if card["repositories"]:
            block += ["| Repository / 仓库 | Resources / 资源 |", "| --- | --- |"]
            for repo in card["repositories"]:
                links = " · ".join(resource_link(rid) for rid in repo["resources"]) or "—"
                block.append(f"| [{repo['name']}]({repo['url']}) | {links} |")
        else:
            block.append("No owned repository recorded. / 暂未记录名下仓库。")
        block += ["", "## Paper-scoped affiliations / 论文署名机构", ""]
        if card["persons"]:
            for person in card["persons"]:
                label = person["label"]
                scope = resource_link(person["resource"]) if person["resource"] else "—"
                block.append(f"- {label[0]} / {label[1]} — {scope}")
            block += ["", "Affiliations are scoped to the named paper's author block; they do not establish current employment.",
                      "", "署名关系限定于所标注论文的作者块，不代表当前雇佣关系。"]
        else:
            block.append("No reviewed affiliation recorded. / 暂未记录经过审阅的署名机构关系。")
        block += ["", "## Evidence / 来源依据", ""]
        for source in card["evidence"]:
            retrieved = f" · {source['retrieved_at']}" if source.get("retrieved_at") else ""
            block.append(f"- [{source['url']}]({source['url']}) — {source['locator']} ({source['kind']}{retrieved})")
        block += ["", "Cards aggregate recorded graph evidence; they are not a complete directory of an organization's work.",
                  "", "卡片聚合已记录的图谱证据，并非该机构全部工作的完整名录。"]
        outputs[root / "resources/organizations" / (card["slug"] + ".md")] = generated + "\n".join(block) + "\n"
    return outputs
