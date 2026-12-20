# verilog-agent-mcp-docker (Pi Edition)

<!-- metadata
{
  "id": "verilog-agent-mcp-docker",
  "title": "verilog-agent-mcp-docker (Pi Edition)",
  "name": "verilog-agent-mcp-docker",
  "direction": "agent-infrastructure",
  "date": null,
  "date_basis": "unknown",
  "tags": [
    "infrastructure",
    "tool-use",
    "rtl",
    "repository-level"
  ],
  "types": [
    "project",
    "platform"
  ],
  "links": [
    {
      "label": "Docker packaging and MCP proxy",
      "url": "https://github.com/Hana-ame/verilog-agent-mcp-docker",
      "kind": "repository"
    }
  ],
  "related": [],
  "also_in": [
    "verification-debugging"
  ],
  "summary": [
    "Packages local RTL/document retrieval and five structural-analysis tools as Docker MCP services for Pi Coding Agent.",
    "为 Pi Coding Agent 打包本地 RTL／文档检索与五项结构分析工具，提供 Docker MCP 服务。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** Not recorded / 待核实
- **Date basis / 日期依据：** Date not recorded / 日期待核实
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** Agent Infrastructure and Overviews / Agent 基础设施与综述
- **Tags / 标签：** [Infrastructure / 基础设施](../tags/infrastructure.md) · [Tool use / 工具调用](../tags/tool-use.md) · [RTL / RTL](../tags/rtl.md) · [Repository-level tasks / 仓库级任务](../tags/repository-level.md)

## Links / 相关链接

- **Repository / 仓库：** [Docker packaging and MCP proxy](https://github.com/Hana-ame/verilog-agent-mcp-docker)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [Hana-ame/verilog-agent-mcp-docker](https://github.com/Hana-ame/verilog-agent-mcp-docker) | 0 | 2026-12-10T22:50:56Z | 2026-12-20T19:52:23Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

This project packages corvidex-mcp retrieval and a restricted fpga_toolbox MCP interface for Pi Coding Agent. The five exposed structural-analysis tools resolve dependencies, extract interfaces and classify buses, registers and FIFOs. The repository supplies Docker build scripts, offline bundle export, MCP configuration and the proxy implementation.

Structural analysis requires the external fpga_toolbox repository and the supplied classifier patch. The earliest recorded implementation commit is dated 10 December 2026. The first public release date remains unverified, so the catalog records the publication date as unknown.

## 简体中文

该项目为 Pi Coding Agent 打包 corvidex-mcp 检索服务和限定工具范围的 fpga_toolbox MCP 接口。五项结构分析工具用于解析依赖、提取接口，以及识别总线、寄存器和 FIFO。仓库提供 Docker 构建脚本、离线包导出、MCP 配置与代理实现。

结构分析依赖外部 fpga_toolbox 仓库及项目提供的分类器补丁。最早记录的实现提交日期为 2026 年 12 月 10 日；首次公开发布日期待核实，因此目录将发布日期记为未知。
