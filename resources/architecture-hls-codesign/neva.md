# NEVA: Natural-Language Co-Evolution and Validation of Microarchitectures

<!-- metadata
{
  "id": "neva",
  "title": "NEVA: Natural-Language Co-Evolution and Validation of Microarchitectures",
  "name": "NEVA",
  "direction": "architecture-hls-codesign",
  "date": "2026-11-24",
  "date_basis": "source",
  "tags": ["architecture", "specification", "tool-use", "evaluation"],
  "types": ["paper"],
  "links": [
    {"label": "Original paper", "url": "https://arxiv.org/abs/2611.33346", "kind": "paper"},
    {"label": "Full text: methodology and hardware-realizability limits", "url": "https://arxiv.org/html/2611.33346v1", "kind": "source"}
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "Evolves joint natural-language specifications for cache replacement and prefetching using research-derived ideas, hardware constraints and simulator feedback.",
    "结合论文知识、硬件约束与仿真反馈，联合演化缓存替换和预取策略的自然语言规格。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-24
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Architecture, HLS and Hardware/Software Co-design / 架构探索、HLS 与软硬件协同设计
- **Tags / 标签：** [Architecture exploration / 架构探索](../tags/architecture.md) · [Specifications / 规格推断](../tags/specification.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [Original paper](https://arxiv.org/abs/2611.33346)
- **Source / 原始来源：** [Full text: methodology and hardware-realizability limits](https://arxiv.org/html/2611.33346v1)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7240036095)
- **DOI：** [10.48550/arxiv.2611.33346](https://doi.org/10.48550/arxiv.2611.33346)
- **Fetched (UTC) / 采集时间：** 2026-11-30T01:27:47Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

[NEVA](https://arxiv.org/abs/2611.33346), first submitted on **2026-11-24**, builds a knowledge library from microarchitecture research and evolves natural-language specifications for interacting LLC replacement and L2 prefetching policies. It translates specifications into simulator implementations, checks hardware storage constraints and specification consistency, and feeds performance diagnostics into further evolution.

The [evaluation and discussion](https://arxiv.org/html/2611.33346v1) report single-core gains over Pythia–Mockingjay, but no statistically significant gain in the evaluated multicore configuration. Results come from ChampSim: storage accounting does not constrain combinational logic complexity or model hardware execution latency, so the checks do not establish physical realizability. The communication interface is fixed, and generalization beyond these policy types remains untested.

## 简体中文

[NEVA](https://arxiv.org/abs/2611.33346) 首次提交于 **2026-11-24**，从微架构论文建立知识库，联合演化相互协作的末级缓存替换与 L2 预取策略的自然语言规格。框架将规格转为仿真器实现，检查硬件存储约束及规格一致性，并用性能诊断反馈指导后续演化。

[实验与讨论](https://arxiv.org/html/2611.33346v1)报告了相对 Pythia–Mockingjay 的单核收益，但在所测多核配置中没有统计显著的提升。结果来自 ChampSim；存储量检查不约束组合逻辑复杂度，也不建模硬件执行延迟，因此不能据此确认物理可实现性。策略之间的通信接口固定，能否推广到其他策略类型仍待验证。
