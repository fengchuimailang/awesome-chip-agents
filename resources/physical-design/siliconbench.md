# SILICONBENCH-V1.0: Benchmarking Agents on Full-Stack Front-to-Back Silicon Engineering

<!-- metadata
{
  "id": "siliconbench",
  "title": "SILICONBENCH-V1.0: Benchmarking Agents on Full-Stack Front-to-Back Silicon Engineering",
  "name": "SiliconBench v1.0",
  "direction": "physical-design",
  "date": "2026-11-21",
  "date_basis": "source",
  "tags": ["rtl", "eda-flow", "repository-level", "benchmark", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "SiliconBench v1.0 paper", "url": "https://arxiv.org/abs/2612.20526", "kind": "paper"},
    {"label": "Harbor tasks and verifiers", "url": "https://github.com/hkust-zhiyao/SiliconBench", "kind": "repository"},
    {"label": "Task explorer and leaderboard", "url": "https://siliconbench.github.io/", "kind": "source"},
    {"label": "Benchmark artifact archive", "url": "https://github.com/hkust-zhiyao/SiliconBench/commit/00013f96c553e33902b1dfb569c1933facf8bf05", "kind": "source"}
  ],
  "related": ["eda-flow-bench", "hwe-bench-bug-repair"],
  "also_in": ["rtl-generation", "verification-debugging"],
  "summary": ["Benchmarks agents on 94 SystemVerilog repository tasks with checks spanning RTL simulation, synthesis, timing and physical implementation.", "通过 94 项 SystemVerilog 仓库级任务评测 Agent，检查覆盖 RTL 仿真、综合、时序和物理实现。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-11-21
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Repository-level tasks / 仓库级任务](../tags/repository-level.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [SiliconBench v1.0 paper](https://arxiv.org/abs/2612.20526)
- **Repository / 仓库：** [Harbor tasks and verifiers](https://github.com/hkust-zhiyao/SiliconBench)
- **Source / 原始来源：** [Task explorer and leaderboard](https://siliconbench.github.io/)
- **Source / 原始来源：** [Benchmark artifact archive](https://github.com/hkust-zhiyao/SiliconBench/commit/00013f96c553e33902b1dfb569c1933facf8bf05)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252404302)
- **DOI：** [10.48550/arxiv.2612.20526](https://doi.org/10.48550/arxiv.2612.20526)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [hkust-zhiyao/SiliconBench](https://github.com/hkust-zhiyao/SiliconBench) | 7 | 2026-11-21T15:27:21Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [EDA Flow Bench](../../resources/physical-design/eda-flow-bench.md)
- [HWE-Bench · Bug repair](../../resources/verification-debugging/hwe-bench-bug-repair.md)
<!-- resource:end -->

## English

SiliconBench packages 94 engineering tasks from 30 open-source SystemVerilog repositories in Harbor. A separate verifier grades each task using the checks it requires, which can include functional simulation, synthesis, gate-level verification, static timing and physical implementation. The repository provides task workspaces, reference solutions and verification tools.

The project site and benchmark artifacts were publicly available on 21 November 2026. The preprint appeared in the 15 December arXiv announcement.

## 简体中文

SiliconBench 从 30 个开源 SystemVerilog 仓库整理了 94 项工程任务，并以 Harbor 格式提供。独立验证环境按各任务要求执行功能仿真、综合、门级验证、静态时序和物理实现等检查。仓库提供任务工作区、参考解法和评测工具。

项目站和基准材料已有 2026 年 11 月 21 日的公开记录。预印本随后列入 12 月 15 日的 arXiv 公告。
