# Phase-Aware Monte Carlo Tree Search with LLM-Guided Proposal for Multi-Objective Physical Design Tuning

<!-- metadata
{
  "id": "pilot-agent",
  "title": "Phase-Aware Monte Carlo Tree Search with LLM-Guided Proposal for Multi-Objective Physical Design Tuning",
  "name": "PILOT-Agent",
  "direction": "physical-design",
  "date": "2026-11-27",
  "date_basis": "source",
  "tags": ["physical-design", "ppa", "evaluation", "eda-flow"],
  "types": ["paper"],
  "links": [
    {"label": "Phase-Aware Monte Carlo Tree Search with LLM-Guided Proposal for Multi-Objective Physical Design Tuning", "url": "https://arxiv.org/abs/2611.37032", "kind": "paper"}
  ],
  "related": ["place-reasoner-beta", "agentic-bbo-bench"],
  "also_in": ["architecture-hls-codesign"],
  "summary": [
    "Uses phase-aware Monte Carlo tree search and LLM-generated candidates to tune physical-design flows for clean-feasible multi-objective PPA results.",
    "结合分阶段蒙特卡洛树搜索与 LLM 候选生成，调优物理设计流程以寻找满足约束的多目标 PPA 结果。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-27
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Evaluation / 评测](../tags/evaluation.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md)

## Links / 相关链接

- **Paper / 论文：** [Phase-Aware Monte Carlo Tree Search with LLM-Guided Proposal for Multi-Objective Physical Design Tuning](https://arxiv.org/abs/2611.37032)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241608132)
- **DOI：** [10.48550/arxiv.2611.37032](https://doi.org/10.48550/arxiv.2611.37032)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [PlaceReasoner-Beta](../../resources/physical-design/place-reasoner-beta.md)
- [AgenticBBO-Bench](../../resources/architecture-hls-codesign/agentic-bbo-bench.md)
<!-- resource:end -->

## English

[PILOT-Agent](https://arxiv.org/abs/2611.37032) formulates physical-design tuning as Monte Carlo tree search over configuration prefixes aligned with the ordered stages of a design flow. An LLM proposal agent generates candidates for the next phase; a surrogate screens candidates, while an archive-aware tree policy allocates costly full-flow evaluations toward clean-feasible Pareto improvements.

The paper reports lower hypervolume and coverage error than its strongest baselines under the same evaluation budget, by 31% and 52%, respectively. The work was accepted to ASP-DAC 2027. The paper links a code repository that was unavailable when checked, so this record links to the preprint only.

## 简体中文

[PILOT-Agent](https://arxiv.org/abs/2611.37032) 将物理设计调参表述为蒙特卡洛树搜索，并按设计流程的阶段顺序扩展配置前缀。LLM 提案 Agent 为下一阶段生成候选方案，代理模型筛选候选，结合历史结果的树策略则将成本较高的完整流程评估分配给可能改善可行 Pareto 前沿的方案。

论文报告，在相同评估预算下，相比最强基线，超体积误差和覆盖误差分别降低 31% 和 52%。该工作被 ASP-DAC 2027 接收。论文所链接的代码仓库在核查时无法访问，因此此处仅链接预印本。
