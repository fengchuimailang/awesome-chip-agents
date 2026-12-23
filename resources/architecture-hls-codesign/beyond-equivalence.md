# Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents

<!-- metadata
{
  "id": "beyond-equivalence",
  "title": "Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents",
  "name": "Beyond Equivalence",
  "direction": "architecture-hls-codesign",
  "date": "2026-12-01",
  "date_basis": "source",
  "tags": ["rtl", "architecture", "ppa", "tool-use", "evaluation"],
  "types": ["paper"],
  "links": [
    {
      "label": "Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents",
      "url": "https://arxiv.org/abs/2612.01783",
      "kind": "paper"
    }
  ],
  "related": [],
  "also_in": ["verification-debugging"],
  "summary": [
    "Studies LLM-agent RTL optimization under task-level verification, allowing schedule and internal architecture changes while measuring area, runtime, and energy.",
    "研究任务级验证下的 LLM Agent RTL 优化，在允许改变时序和内部架构的同时评估面积、运行时间与能耗。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-01
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Architecture, HLS and Hardware/Software Co-design / 架构探索、HLS 与软硬件协同设计
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Architecture exploration / 架构探索](../tags/architecture.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents](https://arxiv.org/abs/2612.01783)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7242178664)
- **DOI：** [10.48550/arxiv.2612.01783](https://doi.org/10.48550/arxiv.2612.01783)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

### Papers

[Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents](https://arxiv.org/abs/2612.01783) (2026-12-01, accepted at the NeurIPS 2026 Workshop on AI for Chip Design) studies an LLM optimization agent on six RTL benchmarks. It compares cycle-by-cycle equivalence with task-level verification that preserves functional outputs while allowing changes to schedules, memory access order, and internal architecture. The paper reports up to 82% area-runtime-product improvement under task-level freedom, and a matrix-multiplication case with 28% lower energy after switching to an energy-directed objective. These are preprint results.

## 简体中文

### 论文

[Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents](https://arxiv.org/abs/2612.01783)（2026-12-01，已被 NeurIPS 2026 AI for Chip Design Workshop 接收）在六个 RTL 基准上研究 LLM 优化 Agent，比较逐周期等价验证与任务级验证。后者保持输入输出功能正确，同时允许改变时序、访存顺序和内部架构。论文报告任务级自由度下的面积-运行时间乘积最高改善 82%；在矩阵乘法案例中改用能耗导向目标后，能耗比基线降低 28%。以上为预印本结果。
