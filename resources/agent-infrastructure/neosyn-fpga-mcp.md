# neosyn-fpga-mcp

<!-- metadata
{
  "id": "neosyn-fpga-mcp",
  "title": "neosyn-fpga-mcp",
  "name": "Neosyn FPGA MCP",
  "direction": "agent-infrastructure",
  "date": null,
  "date_basis": "unknown",
  "tags": [
    "infrastructure",
    "tool-use",
    "eda-flow"
  ],
  "types": [
    "project",
    "platform"
  ],
  "links": [
    {
      "label": "Official documentation or announcement",
      "url": "https://neosyn.io/docs/agent-kit",
      "kind": "source"
    },
    {
      "label": "Project repository",
      "url": "https://github.com/Neosyn-Logic/cg-agent-kit",
      "kind": "repository"
    }
  ],
  "related": [],
  "also_in": [
    "architecture-hls-codesign"
  ],
  "summary": [
    "MCP server exposing C-ground FPGA compilation, simulation and synthesis checks to agents.",
    "向 Agent 提供 C-ground FPGA 编译、仿真和综合检查的 MCP 服务。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** Not recorded / 待核实
- **Date basis / 日期依据：** Date not recorded / 日期待核实
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** Agent Infrastructure and Overviews / Agent 基础设施与综述
- **Tags / 标签：** [Infrastructure / 基础设施](../tags/infrastructure.md) · [Tool use / 工具调用](../tags/tool-use.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md)

## Links / 相关链接

- **Source / 原始来源：** [Official documentation or announcement](https://neosyn.io/docs/agent-kit)
- **Repository / 仓库：** [Project repository](https://github.com/Neosyn-Logic/cg-agent-kit)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [Neosyn-Logic/cg-agent-kit](https://github.com/Neosyn-Logic/cg-agent-kit) | 1 | 2026-12-07T13:35:03Z | 2026-12-14T06:13:41Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

The server exposes the C-ground toolchain to agents, including Verilog generation and diagnostics. Compilation requires a separate compiler JAR, with optional external synthesis and simulation tools. The first public date has not been established.

## 简体中文

该服务向 Agent 提供 C-ground 工具链，包括 Verilog 生成和诊断。编译需要单独的编译器 JAR，综合与仿真检查可使用外部工具。首次公开日期尚未确认。
