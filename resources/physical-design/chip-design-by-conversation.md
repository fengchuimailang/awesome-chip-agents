# Chip Design by Conversation: A 125 mm^2 NPU Array from RTL to Layout

<!-- metadata
{
  "id": "chip-design-by-conversation",
  "title": "Chip Design by Conversation: A 125 mm^2 NPU Array from RTL to Layout",
  "name": "Chip Design by Conversation",
  "direction": "physical-design",
  "date": "2026-12-22",
  "date_basis": "source",
  "tags": ["physical-design", "rtl", "eda-flow", "tool-use", "ppa"],
  "types": ["paper", "project"],
  "links": [
    {"label": "Chip Design by Conversation: A 125 mm^2 NPU Array from RTL to Layout", "url": "https://arxiv.org/abs/2612.36377", "kind": "paper"},
    {"label": "NPU RTL, verification, implementation and ECO scripts", "url": "https://github.com/AnonymousR2021/chip-design-by-conversation", "kind": "repository"}
  ],
  "related": [],
  "also_in": ["rtl-generation"],
  "summary": ["Documents a human-operated, LLM-driven RTL-to-GDSII implementation of an NPU GEMM array using Yosys and OpenROAD, with incremental ECO and closure evidence.", "记录由人操作、LLM 驱动的 NPU GEMM 阵列 RTL 到 GDSII 实践，使用 Yosys 与 OpenROAD，并提供增量 ECO 与收敛证据。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-22
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [RTL / RTL](../tags/rtl.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Tool use / 工具调用](../tags/tool-use.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md)

## Links / 相关链接

- **Paper / 论文：** [Chip Design by Conversation: A 125 mm^2 NPU Array from RTL to Layout](https://arxiv.org/abs/2612.36377)
- **Repository / 仓库：** [NPU RTL, verification, implementation and ECO scripts](https://github.com/AnonymousR2021/chip-design-by-conversation)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7254015983)
- **DOI：** [10.48550/arxiv.2612.36377](https://doi.org/10.48550/arxiv.2612.36377)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [AnonymousR2021/chip-design-by-conversation](https://github.com/AnonymousR2021/chip-design-by-conversation) | 7 | 2026-12-24T23:49:34Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

Submitted on 22 December 2026, this case study follows a non-expert using Claude Opus 5.5 through chat to generate RTL, verification, implementation and ECO scripts. The human runs large jobs on a university cluster and returns logs to the model. The author reports a 262,144-MAC GEMM array on a 125 mm² ASAP7 layout, with setup closure at 700 MHz in slow and typical corners and hold closure in the fast corner. Incremental ECO rounds repair residual max-transition violations. The physical implementation covers the GEMM array, uses abstract SRAM macros and omits an IO ring. Further variation analysis and signoff checks remain. The repository provides RTL, tests, flow scripts, reports and provenance records, with the final GDS attached to a release. [Paper](https://arxiv.org/abs/2612.36377) · [Official repository](https://github.com/AnonymousR2021/chip-design-by-conversation)

## 简体中文

该案例研究于 2026 年 12 月 22 日提交，记录无芯片设计背景的使用者通过对话让 Claude Opus 5.5 生成 RTL、验证、实现及 ECO 脚本的过程。大型任务由人在高校集群上运行，再将日志反馈给模型。作者报告，在 125 mm² 的 ASAP7 版图上实现了包含 262,144 个 MAC 的 GEMM 阵列，在慢角和典型角下达到 700 MHz setup 收敛，并在快角下实现 hold 收敛，通过增量 ECO 修复残余最大转换时间违规。物理实现覆盖 GEMM 阵列，使用抽象 SRAM 宏且省略 IO 环，仍需进一步进行工艺变化分析及签核检查。仓库提供 RTL、测试、流程脚本、报告与产物追溯记录，最终 GDS 附于发布版本中。[论文](https://arxiv.org/abs/2612.36377) · [官方仓库](https://github.com/AnonymousR2021/chip-design-by-conversation)
