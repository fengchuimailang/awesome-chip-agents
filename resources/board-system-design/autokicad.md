# kicad-auto

<!-- metadata
{
  "id": "autokicad",
  "title": "kicad-auto",
  "name": "AutoKiCad",
  "direction": "board-system-design",
  "date": null,
  "date_basis": "unknown",
  "tags": ["board", "generation", "tool-use", "drc", "infrastructure"],
  "types": ["project", "platform"],
  "links": [
    {"label": "MCP server, agent skills and Rust router", "url": "https://github.com/OHNope/AutoKiCad", "kind": "repository"},
    {"label": "Recorded design run and limitations", "url": "https://github.com/OHNope/AutoKiCad/blob/main/README.md", "kind": "source"}
  ],
  "related": ["flux-ai"],
  "also_in": ["agent-infrastructure"],
  "summary": [
    "Connects agents to a staged KiCad workflow for schematic generation, PCB placement and routing, design-rule review and manufacturing export.",
    "通过分阶段 KiCad 流程为 Agent 提供原理图生成、PCB 布局布线、设计规则审查与制造文件导出。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** Not recorded / 待核实
- **Date basis / 日期依据：** Date not recorded / 日期待核实
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** Board, Packaging and System Design / 板级、封装与系统设计
- **Tags / 标签：** [Board / PCB / 板级 / PCB](../tags/board.md) · [Code generation / 代码生成](../tags/generation.md) · [Tool use / 工具调用](../tags/tool-use.md) · [DRC / DRC](../tags/drc.md) · [Infrastructure / 基础设施](../tags/infrastructure.md)

## Links / 相关链接

- **Repository / 仓库：** [MCP server, agent skills and Rust router](https://github.com/OHNope/AutoKiCad)
- **Source / 原始来源：** [Recorded design run and limitations](https://github.com/OHNope/AutoKiCad/blob/main/README.md)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [OHNope/AutoKiCad](https://github.com/OHNope/AutoKiCad) | 0 | 2026-11-29T14:37:44Z | 2026-11-30T01:27:46Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [Flux.ai](../../resources/board-system-design/flux-ai.md)
<!-- resource:end -->

## English

[AutoKiCad](https://github.com/OHNope/AutoKiCad), titled **kicad-auto** in its README, combines an MCP server, agent skills and a Rust router. Agents work from written requirements through schematics, placement, routing and Gerber export. Deterministic checks cover connectivity, ERC/DRC and routing geometry; review artifacts are tied to design hashes to reject stale results. The repository provides tests, a routing benchmark harness and an author-recorded board-design replay.

The project is alpha software. It requires KiCad 11 / 10.99 nightly, supports only single-sheet schematics, and exposes no circuit simulation through MCP. Windows lacks end-to-end coverage. The GitHub repository was created on **2026-11-28**, but that does not establish the work's first public release; its publication date remains unverified. The replay is an author demonstration, not an independent evaluation.

## 简体中文

[AutoKiCad](https://github.com/OHNope/AutoKiCad) 在 README 中使用 **kicad-auto** 名称，组合 MCP 服务、Agent skills 与 Rust 布线器，让 Agent 从文字需求逐步完成原理图、布局、布线与 Gerber 导出。确定性检查覆盖连通性、ERC/DRC 和布线几何；审查材料绑定设计哈希，避免复用过期结果。仓库提供测试、布线基准执行工具及作者录制的板级设计回放。

项目处于 alpha 阶段，要求 KiCad 11 / 10.99 nightly，仅支持单页原理图，尚未通过 MCP 提供电路仿真；Windows 也缺少端到端测试覆盖。GitHub 仓库创建于 **2026-11-28**，但创建时间不能证明工作的首次公开发布，因此发布日期保留待核实。回放属于作者演示，并非独立评测。
