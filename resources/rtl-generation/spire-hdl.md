# Spire: A Python-Embedded HDL with Built-in Synthesis Optimization

<!-- metadata
{
  "id": "spire-hdl",
  "title": "Spire: A Python-Embedded HDL with Built-in Synthesis Optimization",
  "name": "Spire HDL",
  "direction": "rtl-generation",
  "date": "2026-06",
  "date_basis": "arxiv-month",
  "tags": ["rtl", "generation", "eda-flow", "ppa", "tool-use"],
  "types": ["project"],
  "links": [
    {"label": "Spire HDL implementation (BSD-3-Clause-Clear)", "url": "https://github.com/huawei-csl/spire-hdl", "kind": "repository"},
    {"label": "PyPI package", "url": "https://pypi.org/project/spire-hdl/", "kind": "source"},
    {"label": "RTLScout paper introducing Spire (PDF)", "url": "https://arxiv.org/pdf/2606.06530", "kind": "paper"}
  ],
  "related": ["rtlscout", "verilax", "beyond-equivalence"],
  "also_in": ["physical-design"],
  "summary": [
    "Python-embedded HDL that compiles to synthesizable Verilog and AIG netlists, with built-in logic and arithmetic optimization for agent-driven RTL generation.",
    "Python 内嵌 HDL，可编译为可综合 Verilog 与 AIG 网表，内置逻辑与算术优化，面向智能体驱动的 RTL 生成。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-06
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Open-source project / 开源项目
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Repository / 仓库：** [Spire HDL implementation (BSD-3-Clause-Clear)](https://github.com/huawei-csl/spire-hdl)
- **Source / 原始来源：** [PyPI package](https://pypi.org/project/spire-hdl/)
- **Paper / 论文：** [RTLScout paper introducing Spire (PDF)](https://arxiv.org/pdf/2606.06530)

## Paper citations / 论文引用

- **OpenAlex：** [10 citations / 次引用](https://openalex.org/W7163905057)
- **DOI：** [10.48550/arxiv.2606.06530](https://doi.org/10.48550/arxiv.2606.06530)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [huawei-csl/spire-hdl](https://github.com/huawei-csl/spire-hdl) | 57 | 2026-12-26T22:34:02Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [RTLScout](../../resources/rtl-generation/rtlscout.md)
- [Verilax / NDF](../../resources/physical-design/verilax.md)
- [Beyond Equivalence](../../resources/architecture-hls-codesign/beyond-equivalence.md)
<!-- resource:end -->

## English

[Spire](https://github.com/huawei-csl/spire-hdl) is a Python-embedded domain-specific language for RTL generation from Huawei CSL. It compiles hardware descriptions to synthesizable Verilog and AIG netlists and ships a cycle-accurate simulator. Unlike a conventional HDL where optimization intent lives outside the source, Spire lets a designer or agent declare optimization goals locally per subcircuit. Built-in passes use ABC and mockturtle for logic optimization and automatically select arithmetic implementations targeting area, delay, or area–delay product. Results of `@abc_optimized` calls are content-addressed and cached, and signals and expressions can be inspected cycle by cycle from Python.

Spire was introduced in the [RTLScout](https://arxiv.org/abs/2606.06530) paper as the HDL written by the LLM agent, and is the starting language used by the [Verilax](https://github.com/huawei-csl/verilax) flow and the [Beyond Equivalence](https://arxiv.org/abs/2612.01783) study. The paper reports that, on 14 RTLRewriter benchmarks, a Spire-based agent pipeline achieved 16.3% lower mean per-case Yosys cell count than an otherwise identical Verilog pipeline; this is a paper-reported result. The repository is distributed as the `spire-hdl` PyPI package under a BSD-3-Clause-Clear license.

## 简体中文

[Spire](https://github.com/huawei-csl/spire-hdl) 是华为 CSL 推出的 Python 内嵌 RTL 生成领域专用语言。它把硬件描述编译为可综合的 Verilog 与 AIG 网表，并提供周期精确模拟器。与传统 HDL 把优化意图放在源码之外不同，Spire 允许设计者或智能体在源码中逐子电路局部声明优化目标。内置优化流程使用 ABC 与 mockturtle 做逻辑优化，并面向面积、延迟或面积–延迟积自动选择算术电路实现；`@abc_optimized` 的结果按内容寻址缓存，信号与表达式可在 Python 中逐周期检查。

Spire 在 [RTLScout](https://arxiv.org/abs/2606.06530) 论文中作为智能体书写的 HDL 被提出，也是 [Verilax](https://github.com/huawei-csl/verilax) 流程和 [Beyond Equivalence](https://arxiv.org/abs/2612.01783) 研究使用的起始语言。论文报告：在 14 个 RTLRewriter 基准上，Spire 流水线比其余条件相同的 Verilog 流水线平均单例 Yosys cell 数低 16.3%；此为论文自报结果。仓库以 `spire-hdl` 的 PyPI 包发布，采用 BSD-3-Clause-Clear 许可。
