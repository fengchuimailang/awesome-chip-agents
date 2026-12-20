# Evaluating AI Agents on Open-Ended Computer Architecture Design

<!-- metadata
{
  "id": "archeval-bench",
  "title": "Evaluating AI Agents on Open-Ended Computer Architecture Design",
  "name": "ArchEval-Bench",
  "direction": "architecture-hls-codesign",
  "date": "2026-07",
  "date_basis": "arxiv-month",
  "tags": ["architecture", "benchmark", "simulation", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "ArchEval v1 paper", "url": "https://arxiv.org/abs/2612.21142", "kind": "paper"},
    {"label": "ArchEval v0.5 preprint", "url": "https://arxiv.org/abs/2607.03601v1", "kind": "paper"},
    {"label": "Project website and evaluation results", "url": "https://comp-archeval.org/", "kind": "source"},
    {"label": "Task runner and release status", "url": "https://comp-archeval.org/run.html", "kind": "source"}
  ],
  "related": ["archagent", "neva"],
  "also_in": [],
  "summary": ["Evaluates AI agents on 15 open-ended computer architecture tasks using held-out workloads and published and improved baselines.", "在 15 项开放式计算机体系结构任务上，利用留出工作负载、已发表基线和改进基线评测 AI Agent。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-07
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Architecture, HLS and Hardware/Software Co-design / 架构探索、HLS 与软硬件协同设计
- **Tags / 标签：** [Architecture exploration / 架构探索](../tags/architecture.md) · [Benchmark / 基准](../tags/benchmark.md) · [Simulation / 仿真](../tags/simulation.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [ArchEval v1 paper](https://arxiv.org/abs/2612.21142)
- **Paper / 论文：** [ArchEval v0.5 preprint](https://arxiv.org/abs/2607.03601v1)
- **Source / 原始来源：** [Project website and evaluation results](https://comp-archeval.org/)
- **Source / 原始来源：** [Task runner and release status](https://comp-archeval.org/run.html)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252481775)
- **DOI：** [10.48550/arxiv.2612.21142](https://doi.org/10.48550/arxiv.2612.21142)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [ArchAgent](../../resources/architecture-hls-codesign/archagent.md)
- [NEVA](../../resources/architecture-hls-codesign/neva.md)
<!-- resource:end -->

## English

ArchEval v1 builds on the July 2026 v0.5 preprint. The v1 paper appeared in the 15 December 2026 arXiv announcement and introduces ArchEval-Bench, with 15 open-ended tasks in ten areas including branch prediction, memory scheduling and accelerator design. Evaluations use held-out workloads, and most tasks compare submissions with both a published design and a stronger baseline built for the benchmark.

The authors evaluated six agents and report that none outperformed the improved baselines in more than half of its runs. The project site provides task descriptions and results. Its run page lists the benchmark dataset and run command as pending the code release.

## 简体中文

ArchEval v1 延续了 2026 年 7 月的 v0.5 预印本。v1 论文列入 2026 年 12 月 15 日的 arXiv 公告，并介绍 ArchEval-Bench，包含分支预测、内存调度和加速器设计等十个方向的 15 项开放式任务。评测使用留出工作负载，多数任务同时采用已发表设计和为基准专门构建的更强方案作为基线。

作者评测了六个 Agent，报告称没有一个 Agent 能在超过半数的运行中击败改进基线。项目站提供任务介绍与评测结果，运行说明显示基准数据集和运行命令将随代码发布。
