# RTLScout: Joint Agentic Code and Synthesis Optimization for Efficient Digital Circuits

<!-- metadata
{
  "id": "rtlscout",
  "title": "RTLScout: Joint Agentic Code and Synthesis Optimization for Efficient Digital Circuits",
  "name": "RTLScout",
  "direction": "rtl-generation",
  "date": "2026-06",
  "date_basis": "arxiv-month",
  "tags": ["rtl", "editing", "tool-use", "ppa", "benchmark"],
  "types": ["paper", "project"],
  "links": [
    {"label": "RTLScout: Joint Agentic Code and Synthesis Optimization for Efficient Digital Circuits", "url": "https://arxiv.org/abs/2606.06530", "kind": "paper"},
    {"label": "RTLScout agent implementation", "url": "https://github.com/huawei-csl/rtlscout", "kind": "repository"},
    {"label": "RTLScout-Bench suite and leaderboard tooling", "url": "https://github.com/plex1/rtlscout-bench", "kind": "repository"},
    {"label": "Live open-weights leaderboard", "url": "https://plex1.github.io/rtlscout-bench/", "kind": "source"}
  ],
  "related": ["meta-rtl", "eda-rtl-optimization-agent"],
  "also_in": ["physical-design"],
  "summary": [
    "LLM agent jointly optimizes RTL code and logic synthesis with open-source EDA feedback, with a public open-weights model leaderboard.",
    "LLM 智能体结合开源 EDA 反馈协同优化 RTL 代码与逻辑综合，并提供公开的开放权重模型排行榜。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-06
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code editing / 代码编辑](../tags/editing.md) · [Tool use / 工具调用](../tags/tool-use.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Benchmark / 基准](../tags/benchmark.md)

## Links / 相关链接

- **Paper / 论文：** [RTLScout: Joint Agentic Code and Synthesis Optimization for Efficient Digital Circuits](https://arxiv.org/abs/2606.06530)
- **Repository / 仓库：** [RTLScout agent implementation](https://github.com/huawei-csl/rtlscout)
- **Repository / 仓库：** [RTLScout-Bench suite and leaderboard tooling](https://github.com/plex1/rtlscout-bench)
- **Source / 原始来源：** [Live open-weights leaderboard](https://plex1.github.io/rtlscout-bench/)

## Paper citations / 论文引用

- **OpenAlex：** [10 citations / 次引用](https://openalex.org/W7163905057)
- **DOI：** [10.48550/arxiv.2606.06530](https://doi.org/10.48550/arxiv.2606.06530)
- **Fetched (UTC) / 采集时间：** 2026-12-21T04:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [huawei-csl/rtlscout](https://github.com/huawei-csl/rtlscout) | 78 | 2026-12-17T17:05:00Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |
| [plex1/rtlscout-bench](https://github.com/plex1/rtlscout-bench) | 2 | 2026-12-15T12:27:12Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [Meta-RTL](../../resources/physical-design/meta-rtl.md)
- [EDA-RTL-Optimization-Agent](../../resources/rtl-generation/eda-rtl-optimization-agent.md)
<!-- resource:end -->

## English

[RTLScout](https://arxiv.org/abs/2606.06530) is an autonomous system from Huawei that combines LLM-driven agentic design with logic synthesis optimization and arithmetic architecture selection. An LLM agent iteratively writes, evaluates and refines RTL, guided by delay and area feedback from Yosys and OpenROAD. The agent writes Spire, a Python-embedded HDL introduced by the authors, in which optimization intent is declared locally per subcircuit, selecting logic-synthesis or arithmetic-architecture optimizations. The four-phase pipeline relies entirely on open-source EDA tools and open-weights LLMs.

The authors report that on an IEEE-754-compliant 16-bit floating-point multiplier with subnormal support, RTLScout reduces area by 34% and delay by 38% relative to the starting design and outperforms a commercial-tool reference design on ASAP7; on 14 RTLRewriter benchmarks the Spire-based pipeline achieves 16.3% lower mean per-case Yosys cell count than an otherwise identical Verilog pipeline. These are paper-reported results. The paper also argues that agentic RTL rewriting and synthesis optimization are complementary, with neither alone reaching the full pipeline's result.

The [implementation](https://github.com/huawei-csl/rtlscout) ships a prebuilt EDA Docker image, supports Verilog, Spire HDL and Amaranth flows, single-agent runs and multi-run elite-pool optimization, and can run as an external OpenCode agent in a sandboxed per-run container. [RTLScout-Bench](https://github.com/plex1/rtlscout-bench) uses the agent to benchmark LLM models: each model drives RTLScout for a fixed number of steps on a starting design with a self-checking testbench and a full synthesis flow in the loop, scored by the best verified cost reached. The current suite-v2 (2026-10-12) scores four designs by area × delay on ASAP7 and accepts open-weights models only; run records and artefacts live in a separate data repository so every published number is traceable. The [leaderboard](https://plex1.github.io/rtlscout-bench/) is live and the suite evolves over time.

## 简体中文

[RTLScout](https://arxiv.org/abs/2606.06530) 是华为提出的自主系统，将 LLM 智能体设计、逻辑综合优化与算术架构选择结合起来。LLM 智能体迭代地编写、评估和改进 RTL，由 Yosys 与 OpenROAD 回传的延迟和面积反馈驱动。智能体使用作者引入的 Python 内嵌 HDL——Spire，在源码中逐子电路局部声明优化意图，选择逻辑综合或算术架构优化。四阶段流水线完全依赖开源 EDA 工具与开放权重 LLM。

作者报告：在支持 subnormal 的 IEEE-754 16 位浮点乘法器上，RTLScout 相对起始设计面积降低 34%、延迟降低 38%，并在 ASAP7 上超过商业工具参考设计；在 14 个 RTLRewriter 基准上，Spire 流水线比其余条件相同的 Verilog 流水线平均单例 Yosys cell 数低 16.3%。这些为论文自报结果。论文还论证智能体 RTL 改写与综合优化互补，单独任何一方都达不到完整流水线的效果。

[实现仓库](https://github.com/huawei-csl/rtlscout)提供预构建 EDA Docker 镜像，支持 Verilog、Spire HDL 与 Amaranth 流程、单智能体运行与多运行精英池优化，并可作为外部 OpenCode 智能体在按运行隔离的沙箱容器中执行。[RTLScout-Bench](https://github.com/plex1/rtlscout-bench) 用该智能体评测 LLM 模型：每个模型在起始设计上驱动 RTLScout 跑固定步数，环内包含自检测试台与完整综合流程，以达到的最优已验证成本计分。当前 suite-v2（2026-10-12）在 ASAP7 上按面积 × 延迟评测四个设计，仅接受开放权重模型；运行记录与产物存放在独立数据仓库，保证每个公布数字可追溯。[排行榜](https://plex1.github.io/rtlscout-bench/)持续更新，题集随时间演进。
