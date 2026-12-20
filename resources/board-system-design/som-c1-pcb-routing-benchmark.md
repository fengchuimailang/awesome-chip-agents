# PCB routing benchmark · SOM-C1

<!-- metadata
{
  "id": "som-c1-pcb-routing-benchmark",
  "title": "PCB routing benchmark · SOM-C1",
  "name": "SOM-C1 PCB Routing Benchmark",
  "direction": "board-system-design",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["board", "benchmark", "dataset", "drc", "evaluation"],
  "types": ["benchmark"],
  "links": [
    {"label": "Task, submitted layouts and verification scripts", "url": "https://github.com/mfiumara/pcb-routing-benchmark", "kind": "repository"},
    {"label": "Public archive record", "url": "https://github.com/mfiumara/pcb-routing-benchmark/commit/33895bc8e2750f6ae4b2e95415284d8bd647d5e8", "kind": "source"}
  ],
  "related": ["deeppcb", "pcb-router"],
  "also_in": [],
  "summary": ["Archives 28 agent submissions for placing and routing one six-layer module, with prompts, KiCad checks and review records.", "归档同一六层模组的 28 份 Agent 布局布线方案，并提供任务提示词、KiCad 检查脚本和评审记录。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Board, Packaging and System Design / 板级、封装与系统设计
- **Tags / 标签：** [Board / PCB / 板级 / PCB](../tags/board.md) · [Benchmark / 基准](../tags/benchmark.md) · [Dataset / 数据集](../tags/dataset.md) · [DRC / DRC](../tags/drc.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Repository / 仓库：** [Task, submitted layouts and verification scripts](https://github.com/mfiumara/pcb-routing-benchmark)
- **Source / 原始来源：** [Public archive record](https://github.com/mfiumara/pcb-routing-benchmark/commit/33895bc8e2750f6ae4b2e95415284d8bd647d5e8)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [mfiumara/pcb-routing-benchmark](https://github.com/mfiumara/pcb-routing-benchmark) | 6 | 2026-12-15T16:08:32Z | 2026-12-20T19:52:23Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [DeepPCB](../../resources/board-system-design/deeppcb.md)
- [pcb-router](../../resources/board-system-design/pcb-router.md)
<!-- resource:end -->

## English

This project archived a six-layer module routing task and 28 agent submissions on 15 December 2026 UTC. It provides the KiCad starting design, briefs, submitted boards, automated connectivity and rule checks, and model review records.

The archive compares KiCad scripts, KiCad MCP and a tscircuit-to-KiCad workflow on one board. The tscircuit group had automatic placement and routing requirements and a format conversion step. Those differences and the single-board setup limit conclusions about the individual tools.

## 简体中文

该项目于 2026 年 12 月 15 日（UTC）公开归档一项六层模组布局布线任务和 28 份 Agent 提交。材料包括 KiCad 起始工程、任务说明、提交的板图、自动连通性与设计规则检查，以及模型评审记录。

归档在同一块板上比较 KiCad 脚本、KiCad MCP 和 tscircuit 转 KiCad 工作流。tscircuit 组有自动布局布线要求，还需执行格式转换。不同组的约束差异和单板设置限制了对各工具的归因。
