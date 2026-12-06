# Gradus: Reaching Hard-to-Hit Functional Coverage Targets via Contract-Guided Waypoints

<!-- metadata
{
  "id": "gradus",
  "title": "Gradus: Reaching Hard-to-Hit Functional Coverage Targets via Contract-Guided Waypoints",
  "name": "Gradus",
  "direction": "verification-debugging",
  "date": "2026-12-02",
  "date_basis": "source",
  "tags": ["verification", "formal", "simulation", "memory", "tool-use"],
  "types": ["paper"],
  "links": [
    {
      "label": "Gradus: Reaching Hard-to-Hit Functional Coverage Targets via Contract-Guided Waypoints",
      "url": "https://arxiv.org/abs/2612.03410",
      "kind": "paper"
    }
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "Closes hard-to-hit RTL functional coverage targets using contract-guided LLM agents, simulation, localized bounded model checking and reusable stimulus memory.",
    "结合契约引导的 LLM Agent、仿真、局部有界模型检查与可复用激励记忆，闭合难命中的 RTL 功能覆盖目标。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-02
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Verification / 验证](../tags/verification.md) · [Formal verification / 形式验证](../tags/formal.md) · [Simulation / 仿真](../tags/simulation.md) · [Memory / experience / 记忆与经验](../tags/memory.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Paper / 论文：** [Gradus: Reaching Hard-to-Hit Functional Coverage Targets via Contract-Guided Waypoints](https://arxiv.org/abs/2612.03410)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7242391663)
- **DOI：** [10.48550/arxiv.2612.03410](https://doi.org/10.48550/arxiv.2612.03410)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

### Papers

Gradus (2026-12-02) is a semi-formal LLM-agent framework for hard-to-hit RTL functional cross-coverage targets. It extracts sliced RTL context, plans intermediate waypoints with explicit contracts, and combines simulation with localized bounded model checking to realize transitions. Verified stimulus fragments are retained in persistent Kernel Memory and refined using counterexamples. Across three RISC-V processors and 11 IP cores, the authors report average target closure of 94.4% and 92.1%, respectively, with token usage and runtime reductions of up to 48.5% and 40.9% against the evaluated agentic baselines. These are preprint results. [Paper](https://arxiv.org/abs/2612.03410)

## 简体中文

### 论文

Gradus（2026-12-02）是面向难命中 RTL 功能交叉覆盖目标的半形式化 LLM Agent 框架。它从 RTL 切片中提取上下文，通过显式契约规划中间路标，并结合仿真和局部有界模型检查实现状态迁移。经过验证的激励片段保存在持久化 Kernel Memory 中，并利用反例持续修正。在三个 RISC-V 处理器和 11 个 IP 核上，作者分别报告 94.4% 和 92.1% 的平均目标闭合率，相对所评测的 Agent 基线，Token 用量和运行时间最高分别减少 48.5% 和 40.9%。上述结果来自预印本。[论文](https://arxiv.org/abs/2612.03410)
