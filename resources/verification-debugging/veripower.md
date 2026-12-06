# VeriPower: A Spiral Approach to Agentic Chip Design and Verification

<!-- metadata
{
  "id": "veripower",
  "title": "VeriPower: A Spiral Approach to Agentic Chip Design and Verification",
  "name": "VeriPower",
  "direction": "verification-debugging",
  "date": "2026-12-01",
  "date_basis": "source",
  "tags": ["rtl", "verification", "ppa", "tool-use", "evaluation"],
  "types": ["paper", "project"],
  "links": [
    {
      "label": "VeriPower: A Spiral Approach to Agentic Chip Design and Verification",
      "url": "https://arxiv.org/abs/2612.01084",
      "kind": "paper"
    },
    {
      "label": "VeriPower open-source agent workflow",
      "url": "https://github.com/chipweaver/veripower",
      "kind": "repository"
    },
    {
      "label": "VeriPower benchmark suite",
      "url": "https://github.com/chipweaver/veripower-bench",
      "kind": "repository"
    }
  ],
  "related": ["rtl-repair-framework", "chiprogrambench"],
  "also_in": ["rtl-generation", "architecture-hls-codesign"],
  "summary": [
    "Provides a coding-agent plugin that iterates chip design, verification, and PPA checks under shared requirements and artifact dependencies.",
    "提供面向 Coding Agent 的插件，在共享需求和产物依赖下迭代芯片设计、验证与 PPA 检查。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-01
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Verification / 验证](../tags/verification.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [VeriPower: A Spiral Approach to Agentic Chip Design and Verification](https://arxiv.org/abs/2612.01084)
- **Repository / 仓库：** [VeriPower open-source agent workflow](https://github.com/chipweaver/veripower)
- **Repository / 仓库：** [VeriPower benchmark suite](https://github.com/chipweaver/veripower-bench)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7242198707)
- **DOI：** [10.48550/arxiv.2612.01084](https://doi.org/10.48550/arxiv.2612.01084)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [chipweaver/veripower](https://github.com/chipweaver/veripower) | 14 | 2026-12-04T09:17:28Z | 2026-12-06T22:42:05Z | Snapshot / 快照 |
| [chipweaver/veripower-bench](https://github.com/chipweaver/veripower-bench) | 3 | 2026-09-07T15:21:15Z | 2026-12-06T22:42:05Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [RTL Repair Framework](../../resources/verification-debugging/rtl-repair-framework.md)
- [ChiProgramBench](../../resources/verification-debugging/chiprogrambench.md)
<!-- resource:end -->

## English

### Papers and Projects

[VeriPower](https://arxiv.org/abs/2612.01084) (2026-12-01) is a plugin for general-purpose coding agents that keeps design, verification, and PPA evaluation in a shared spiral workflow. Domain-specific skills, artifact dependencies, and change-impact checks feed results back into subsequent iterations. On three tasks covering a Transformer core, FlashAttention, and a Coral-NPU subsystem, the authors report full acceptance on two tasks with VeriPower compared with none for the agent alone. The [implementation](https://github.com/chipweaver/veripower) and [benchmark suite](https://github.com/chipweaver/veripower-bench) are public.

## 简体中文

### 论文与项目

[VeriPower](https://arxiv.org/abs/2612.01084)（2026-12-01）是面向通用 Coding Agent 的插件，在共享的螺旋式流程中协同设计、验证和 PPA 评估。领域技能、产物依赖及变更影响检查会将结果反馈到后续迭代。在 Transformer 核心、FlashAttention 和 Coral-NPU 子系统三个任务上，作者报告 VeriPower 在其中两项达到完整验收，而单独使用 Agent 时没有任务达到完整验收。[实现](https://github.com/chipweaver/veripower)和[基准套件](https://github.com/chipweaver/veripower-bench)已公开。
