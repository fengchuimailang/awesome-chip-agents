# AnalogTriage: Repair-Routing Orchestration for Analog Circuit Generation with LLM Agents

<!-- metadata
{
  "id": "analogtriage",
  "title": "AnalogTriage: Repair-Routing Orchestration for Analog Circuit Generation with LLM Agents",
  "name": "AnalogTriage",
  "direction": "analog-rf",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["analog-rf", "generation", "sizing", "simulation", "tool-use"],
  "types": ["paper", "project"],
  "links": [
    {"label": "AnalogTriage paper", "url": "https://arxiv.org/abs/2612.23942", "kind": "paper"},
    {"label": "Repair framework and reproduction artifacts", "url": "https://github.com/jellyfish-caption/AnalogTriage", "kind": "repository"}
  ],
  "related": ["analogagent", "trace-analog-sizing"],
  "also_in": [],
  "summary": ["Uses checker-aligned simulation evidence to choose numerical repair, localized netlist edits or broader topology repair for analog circuit generation.", "依据与检查器一致的仿真证据，为模拟电路生成选择数值修复、局部网表编辑或更大范围的拓扑修复。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Code generation / 代码生成](../tags/generation.md) · [Circuit sizing / 电路尺寸优化](../tags/sizing.md) · [Simulation / 仿真](../tags/simulation.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Paper / 论文：** [AnalogTriage paper](https://arxiv.org/abs/2612.23942)
- **Repository / 仓库：** [Repair framework and reproduction artifacts](https://github.com/jellyfish-caption/AnalogTriage)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252495881)
- **DOI：** [10.48550/arxiv.2612.23942](https://doi.org/10.48550/arxiv.2612.23942)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [jellyfish-caption/AnalogTriage](https://github.com/jellyfish-caption/AnalogTriage) | 1 | 2026-12-15T04:50:15Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [AnalogAgent](../../resources/analog-rf/analogagent.md)
- [TRACE](../../resources/analog-rf/trace-analog-sizing.md)
<!-- resource:end -->

## English

AnalogTriage orchestrates analog circuit generation by routing failed candidates to parameter search at fixed topology, local netlist editing or broader bias and topology repair. Its ProbGen component derives graded measurements from checker semantics for validated device-level circuit families. Numerical repairs are accepted after replay through the official checker.

The authors report 38 passes from 60 candidate-paired PhyChip starts, compared with 18 for AnalogPro, and verify the additional passes as fixed-topology numerical repairs. The repository provides implementation and reproduction artifacts. The preprint was submitted on 15 December 2026 and appeared in the 16 December arXiv announcement. The source records acceptance at AAAI 2027, Main Technical Track.

## 简体中文

AnalogTriage 将模拟电路生成中的失败候选分配给固定拓扑参数搜索、局部网表编辑或更大范围的偏置与拓扑修复。ProbGen 组件针对经过验证的器件级电路族，从检查器语义中生成可分级的测量信号。数值修复须经官方检查器重新验证后才予以接受。

作者报告，在 60 个候选配对的 PhyChip 起点上通过 38 个，对照 AnalogPro 通过 18 个，并通过重放确认新增通过项均来自固定拓扑数值修复。仓库提供实现与复现材料。预印本于 2026 年 12 月 15 日提交，并列入 12 月 16 日的 arXiv 公告。原始来源注明该工作已获 AAAI 2027 主技术赛道接收。
