# Noise-Calibrated Benchmarking of Budgeted Physical-Design Flow Tuners for Embedded Hardware Blocks

<!-- metadata
{
  "id": "eda-flow-bench",
  "title": "Noise-Calibrated Benchmarking of Budgeted Physical-Design Flow Tuners for Embedded Hardware Blocks",
  "name": "EDA Flow Bench",
  "direction": "physical-design",
  "date": "2026-12-14",
  "date_basis": "source",
  "tags": ["physical-design", "benchmark", "dataset", "evaluation", "ppa"],
  "types": ["project", "benchmark"],
  "links": [
    {"label": "Reproduction package and data", "url": "https://github.com/yaoss96/eda-flow-bench", "kind": "repository"},
    {"label": "Version 1.0.0 release", "url": "https://github.com/yaoss96/eda-flow-bench/releases/tag/v1.0.0", "kind": "source"}
  ],
  "related": [],
  "also_in": [],
  "summary": ["Provides measured OpenROAD tuning trajectories and offline analysis for comparing physical-design tuners, including LLM agents.", "提供 OpenROAD 调优实测轨迹和离线分析，用于比较包含 LLM Agent 在内的物理设计调优方法。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-14
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [Benchmark / 基准](../tags/benchmark.md) · [Dataset / 数据集](../tags/dataset.md) · [Evaluation / 评测](../tags/evaluation.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md)

## Links / 相关链接

- **Repository / 仓库：** [Reproduction package and data](https://github.com/yaoss96/eda-flow-bench)
- **Source / 原始来源：** [Version 1.0.0 release](https://github.com/yaoss96/eda-flow-bench/releases/tag/v1.0.0)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [yaoss96/eda-flow-bench](https://github.com/yaoss96/eda-flow-bench) | 0 | 2026-12-14T00:05:32Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

This reproduction package compares 12 physical-design tuners, including LLM-based methods, across eight OpenROAD design–technology pairs. The main dataset contains 320 run scores under a six-full-flow-equivalent budget, with stage outcomes, placement-seed trials and analysis code. The protocol defines feasibility and scoring, and the repository provides longer-budget checkpoint data.

Version 1.0.0 was released on 14 December 2026. The package replays measured trajectories and analyses offline. Repeating physical implementation or regenerating model proposals requires additional execution frameworks, tools, designs and model services. The recorded outcomes are the authors' reports.

## 简体中文

该复现包在八个 OpenROAD 设计与工艺组合上比较 12 种物理设计调优方法，其中包括基于 LLM 的方法。主要数据集包含每次预算为六个完整流程等价量的 320 次运行得分、阶段结果、布局随机种子试验和分析代码。评测协议定义了可行性与评分方式，仓库还提供更长预算下的检查点数据。

1.0.0 版发布于 2026 年 12 月 14 日。该包可离线回放实测轨迹并运行分析。重新执行物理实现或生成模型提案需要额外的执行框架、工具、设计和模型服务。记录的结果来自作者报告。
