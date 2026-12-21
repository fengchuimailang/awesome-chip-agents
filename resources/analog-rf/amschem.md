# AMSchem: Automated Schematic Visualization of AMS Circuits via Verifiable Agentic Generation

<!-- metadata
{
  "id": "amschem",
  "title": "AMSchem: Automated Schematic Visualization of AMS Circuits via Verifiable Agentic Generation",
  "name": "AMSchem",
  "direction": "analog-rf",
  "date": "2026-11",
  "date_basis": "arxiv-month",
  "tags": ["analog-rf", "generation", "verification", "benchmark", "tool-use"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "AMSchem: Automated Schematic Visualization of AMS Circuits via Verifiable Agentic Generation", "url": "https://arxiv.org/abs/2611.12333", "kind": "paper"},
    {"label": "AMSchem-Bench dataset and benchmark", "url": "https://www.amschem.com/benchmark", "kind": "source"}
  ],
  "related": ["eeschematic"],
  "also_in": [],
  "summary": [
    "Training-free verifier-guided agent turns AMS netlists into readable schematics, giving analog design agents visual feedback; includes AMSchem-Bench.",
    "免训练、验证器引导的智能体将 AMS 网表转为可读原理图，为模拟设计智能体提供视觉反馈，附 AMSchem-Bench。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-11
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [Benchmark / 基准](../tags/benchmark.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Paper / 论文：** [AMSchem: Automated Schematic Visualization of AMS Circuits via Verifiable Agentic Generation](https://arxiv.org/abs/2611.12333)
- **Source / 原始来源：** [AMSchem-Bench dataset and benchmark](https://www.amschem.com/benchmark)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7225717060)
- **DOI：** [10.48550/arxiv.2611.12333](https://doi.org/10.48550/arxiv.2611.12333)
- **Fetched (UTC) / 采集时间：** 2026-12-21T04:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [EEschematic](../../resources/analog-rf/eeschematic.md)
<!-- resource:end -->

## English

[AMSchem](https://arxiv.org/abs/2611.12333) targets the persistent netlist-to-schematic gap in analog and mixed-signal design: netlists encode connectivity, not visual presentation, so manual conversion into readable schematics is slow and expert-dependent, and LLM-based design tools iterate on circuits they cannot see. The framework is training-free and verifier-guided. It separates circuit-aware visual planning (DrawingIntent) from executable schematic geometry (SchematicIR), applies localized visual feedback with bounded, revalidated repair patches, and uses deterministic validators to enforce device preservation, pin-net consistency and geometric correctness throughout. The authors are from the Eastern Institute of Technology, Ningbo, with collaborators at Shanghai Jiao Tong University, Tsinghua University, UCLA, Cambridge and other institutions.

For evaluation the authors construct [AMSchem-Bench](https://www.amschem.com/benchmark), comprising 64 circuits of 12 types. They report that on the 40-circuit schematic subset, AMSchem with gpt-5.5 achieves 85.0% validity versus 32.5% for direct generation, and that integrated as a visual feedback module in LLM-based analog design, AMSchem resolves all 13 previously failed cases from the AnalogCoder benchmark across five models. These are paper-reported results. The dataset and benchmark are published at the project site; no separate public code repository is recorded.

## 简体中文

[AMSchem](https://arxiv.org/abs/2611.12333) 针对模拟与混合信号设计中长期存在的「网表→原理图」鸿沟：网表只编码连接关系、不编码视觉呈现，人工转换为可读原理图耗时且依赖专家经验，基于 LLM 的设计工具因此只能在「看不见电路」的情况下迭代。该框架免训练、由验证器引导：将电路感知的视觉规划（DrawingIntent）与可执行的原理图几何（SchematicIR）分离，施加局部视觉反馈与有界、需重新验证的修复补丁，并用确定性验证器全程强制器件保留、引脚-网络一致与几何正确。作者来自宁波东方理工大学，合作方包括上海交通大学、清华大学、UCLA、剑桥等机构。

作者构建了 [AMSchem-Bench](https://www.amschem.com/benchmark) 用于评测，含 12 类共 64 个电路。论文报告：在 40 电路原理图子集上，AMSchem 搭配 gpt-5.5 达到 85.0% 有效率（直接生成为 32.5%）；作为视觉反馈模块接入基于 LLM 的模拟设计后，修复了 AnalogCoder 基准上五个模型此前全部失败的 13 个案例。这些为论文自报结果。数据集与基准发布于项目站点；暂未记录独立的公开代码仓库。
