# rtl-debug-agent

<!-- metadata
{
  "id": "rtl-debug-agent",
  "title": "rtl-debug-agent",
  "name": "rtl-debug-agent",
  "direction": "verification-debugging",
  "date": "2026-12-28",
  "date_basis": "source",
  "tags": ["rtl", "debugging", "simulation", "waveform", "tool-use"],
  "types": ["project"],
  "links": [
    {"label": "rtl-debug-agent implementation, MCP tools and evaluation records", "url": "https://github.com/bothrara/rtl-debug-agent", "kind": "repository"},
    {"label": "Initial implementation commit dated 28 December 2026", "url": "https://github.com/bothrara/rtl-debug-agent/commit/9a12dcd2e8d6439ac1c02a07e67c7ea9a494b9fa", "kind": "source"}
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "A small-scale SystemVerilog debugging reference implementation using simulation, waveform inspection, AST driver tracing and patch splitting, with author-reported injected-bug experiments.",
    "使用仿真、波形检查、AST 驱动追踪与补丁拆分的小规模 SystemVerilog 调试参考实现，提供作者报告的注入错误实验。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-28
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Debugging / 调试](../tags/debugging.md) · [Simulation / 仿真](../tags/simulation.md) · [Waveforms / 波形分析](../tags/waveform.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Repository / 仓库：** [rtl-debug-agent implementation, MCP tools and evaluation records](https://github.com/bothrara/rtl-debug-agent)
- **Source / 原始来源：** [Initial implementation commit dated 28 December 2026](https://github.com/bothrara/rtl-debug-agent/commit/9a12dcd2e8d6439ac1c02a07e67c7ea9a494b9fa)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [bothrara/rtl-debug-agent](https://github.com/bothrara/rtl-debug-agent) | — | — | — | Unavailable / 暂不可用 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

rtl-debug-agent iterates between simulation, source and waveform inspection, RTL edits, and verification. It traces signal drivers through a slang syntax tree, splits failed patches to retain useful edits, and exposes its tools through MCP. The repository includes the implementation, small example designs, mutation tools, tests, and evaluation records. The recorded date follows the initial implementation commit dated 28 December 2026.

The author reports repairing 107 of 120 cases with Claude Haiku 4.5, compared with 91 for an ablation disabling patch splitting, the edit pool and review, and 72 for a single-prompt baseline. A repair must also pass 20 random seeds withheld from the agent. These are author-reported results, not independently reproduced for this catalog. The eight designs contain only 29–62 lines each, and the injected bugs are single-token changes. Development and evaluation use the same design families, and the single-prompt baseline has a smaller interaction budget. Treat this as a teaching and prototyping reference. Generalization to new designs, realistic specification errors, and industrial blocks remains unverified. [Implementation, results and limitations](https://github.com/bothrara/rtl-debug-agent)

## 简体中文

rtl-debug-agent 在仿真、源码与波形检查、RTL 修改及验证之间迭代。它通过 slang 语法树追踪信号驱动，拆分失败补丁以保留有效修改，并通过 MCP 暴露工具。仓库包含实现、小型示例设计、变异工具、测试与评测记录。记录日期沿用标注为 2026 年 12 月 28 日的初始实现提交。

作者报告，使用 Claude Haiku 4.5 在 120 个案例中修复 107 个；关闭补丁拆分、编辑池与复查的消融配置修复 91 个，单次提示基线修复 72 个。修复还必须通过未向 Agent 展示的 20 个随机种子检查。以上为作者报告，本目录未独立复现。八个设计各仅有 29–62 行，注入错误为单 token 修改；开发与评测沿用相同设计类别，单次提示基线的交互预算更少。适合作为教学与原型参考，对新设计、真实规格错误及工业模块的泛化能力尚未验证。[实现、结果与局限](https://github.com/bothrara/rtl-debug-agent)
