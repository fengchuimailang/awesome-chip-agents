# MetaEDA-Bench: Can AI Agents Build the Tools That Design Chips?

<!-- metadata
{
  "id": "metaeda-bench",
  "title": "MetaEDA-Bench: Can AI Agents Build the Tools That Design Chips?",
  "name": "MetaEDA-Bench",
  "direction": "physical-design",
  "date": "2026-12-21",
  "date_basis": "source",
  "tags": ["physical-design", "eda-flow", "tool-use", "benchmark", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "MetaEDA-Bench: Can AI Agents Build the Tools That Design Chips?", "url": "https://arxiv.org/abs/2612.35130", "kind": "paper"},
    {"label": "Official benchmark, results and layout explorer", "url": "https://metaeda-bench.com/", "kind": "source"},
    {"label": "Benchmark tasks, evaluator and scoring tools", "url": "https://github.com/hahnyuan/MetaEDA-Bench", "kind": "repository"}
  ],
  "related": [],
  "also_in": ["rtl-generation", "verification-debugging"],
  "summary": ["Evaluates agents that write circuit-specific EDA tools on 15 circuits through 90 standalone tasks and 15 specification-to-layout tasks, with verification and resource-aware scoring.", "通过 15 个电路的 90 项独立任务和 15 项规格到版图任务，评测 Agent 编写专用 EDA 工具的能力，并结合验证结果与资源使用评分。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-21
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [MetaEDA-Bench: Can AI Agents Build the Tools That Design Chips?](https://arxiv.org/abs/2612.35130)
- **Source / 原始来源：** [Official benchmark, results and layout explorer](https://metaeda-bench.com/)
- **Repository / 仓库：** [Benchmark tasks, evaluator and scoring tools](https://github.com/hahnyuan/MetaEDA-Bench)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7253974594)
- **DOI：** [10.48550/arxiv.2612.35130](https://doi.org/10.48550/arxiv.2612.35130)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [hahnyuan/MetaEDA-Bench](https://github.com/hahnyuan/MetaEDA-Bench) | 14 | 2026-12-23T12:35:16Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

MetaEDA-Bench was first submitted on 21 December 2026 and revised on 22 December 2026. Agents develop circuit-specific tools for RTL design, gate-level netlist construction, placement, clock tree synthesis, detailed routing and DRC repair, plus end-to-end specification-to-layout tasks. The benchmark uses 15 open-source circuits and commercial EDA tools to verify outputs. Its MetaEDA Score combines delivery with resource use against fixed references. The official site presents results and layouts, and the repository provides task contracts, stage inputs, an evaluator, scoring scripts and recorded trials. Running design checks requires the documented EDA environment. End-to-end and standalone tasks have different time budgets and timing constraints. [Paper](https://arxiv.org/abs/2612.35130) · [Official site](https://metaeda-bench.com/) · [Benchmark repository](https://github.com/hahnyuan/MetaEDA-Bench)

## 简体中文

MetaEDA-Bench 于 2026 年 12 月 21 日首次提交，并于 12 月 22 日修订。Agent 需要开发面向具体电路的工具，完成 RTL 设计、门级网表构建、布局、时钟树综合、详细布线和 DRC 修复，以及规格到版图的端到端任务。基准包含 15 个开源电路，使用商业 EDA 工具验证输出，MetaEDA Score 综合衡量交付结果及相对固定参考的资源使用情况。官方网站展示结果和版图，仓库提供任务契约、阶段输入、评测器、评分脚本及试验记录。执行设计检查需要文档所述的 EDA 环境，端到端任务与独立任务采用不同的时间预算和时序约束。[论文](https://arxiv.org/abs/2612.35130) · [官方网站](https://metaeda-bench.com/) · [基准仓库](https://github.com/hahnyuan/MetaEDA-Bench)
