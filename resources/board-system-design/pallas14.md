# LLM Tool Use over MCP: Tool-Level Experience and Cross-Server Interoperability in Engineering Design

<!-- metadata
{
  "id": "pallas14",
  "title": "LLM Tool Use over MCP: Tool-Level Experience and Cross-Server Interoperability in Engineering Design",
  "name": "Pallas14",
  "direction": "board-system-design",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["board", "system", "tool-use", "memory", "evaluation"],
  "types": ["paper", "platform"],
  "links": [
    {"label": "Pallas14 tool-use and interoperability paper", "url": "https://arxiv.org/abs/2612.23474", "kind": "paper"}
  ],
  "related": ["deeppcb", "autokicad"],
  "also_in": ["agent-infrastructure"],
  "summary": ["Connects KiCad, ngspice, FreeCAD, Elmer and openEMS through MCP to study tool-specific experience reuse and cross-program engineering workflows.", "通过 MCP 连接 KiCad、ngspice、FreeCAD、Elmer 和 openEMS，研究工具经验复用与跨软件工程流程。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Tool / platform / 工具 / 平台
- **Direction / 方向：** Board, Packaging and System Design / 板级、封装与系统设计
- **Tags / 标签：** [Board / PCB / 板级 / PCB](../tags/board.md) · [System design / 系统设计](../tags/system.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Memory / experience / 记忆与经验](../tags/memory.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [Pallas14 tool-use and interoperability paper](https://arxiv.org/abs/2612.23474)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252496133)
- **DOI：** [10.48550/arxiv.2612.23474](https://doi.org/10.48550/arxiv.2612.23474)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [DeepPCB](../../resources/board-system-design/deeppcb.md)
- [AutoKiCad](../../resources/board-system-design/autokicad.md)
<!-- resource:end -->

## English

Pallas14 lets an LLM agent operate five engineering programs through MCP, retaining tool-specific rules and run records and transferring design files between programs. After training on 15 boards, the authors tested 15 unseen boards twice per condition and report 16 of 30 runs passing all checks with experience, compared with 8 of 30 without. A regulator-board workflow passed 12 of 16 tasks after four environment defects were fixed.

The preprint was submitted on 15 December 2026 and appeared in the 16 December arXiv announcement. On 17 December 2026, the paper-linked GitHub artifact endpoint returned HTTP 404 during review. Artifact availability remains unverified.

## 简体中文

Pallas14 让 LLM Agent 通过 MCP 操作五款工程软件，保留各工具的规则与运行记录，并在软件之间传递设计文件。作者在 15 块训练板之后，对 15 块未见测试板在每种条件下各运行两次，报告使用经验时 30 次运行中有 16 次通过全部检查，未使用经验时为 8 次。修复四处环境缺陷后，一项稳压器板跨软件流程通过了 16 项任务中的 12 项。

预印本于 2026 年 12 月 15 日提交，并列入 12 月 16 日的 arXiv 公告。2026 年 12 月 17 日核验时，论文所链接的 GitHub 材料入口返回 HTTP 404，公开材料的可访问性仍待核实。
