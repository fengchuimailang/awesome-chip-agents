# IIC-OSIC-MCP

<!-- metadata
{
  "id": "iic-osic-mcp",
  "title": "IIC-OSIC-MCP",
  "name": "IIC-OSIC-MCP",
  "direction": "agent-infrastructure",
  "date": "2026-12-10",
  "date_basis": "source",
  "tags": [
    "infrastructure",
    "tool-use",
    "eda-flow",
    "analog-rf",
    "physical-design"
  ],
  "types": [
    "project",
    "platform"
  ],
  "links": [
    {
      "label": "MCP server and agent skills",
      "url": "https://github.com/AuroralDiffraction/IIC-OSIC-MCP",
      "kind": "repository"
    },
    {
      "label": "Version history",
      "url": "https://github.com/AuroralDiffraction/IIC-OSIC-MCP/blob/main/CHANGELOG.md",
      "kind": "source"
    }
  ],
  "related": [],
  "also_in": [
    "analog-rf",
    "physical-design"
  ],
  "summary": [
    "Connects agents to IIC-OSIC-TOOLS through MCP, with analog and digital workflow skills and worked design examples.",
    "通过 MCP 将 Agent 接入 IIC-OSIC-TOOLS，提供模拟与数字设计流程 Skills 及设计实例。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-10
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** Agent Infrastructure and Overviews / Agent 基础设施与综述
- **Tags / 标签：** [Infrastructure / 基础设施](../tags/infrastructure.md) · [Tool use / 工具调用](../tags/tool-use.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Physical design / 物理设计](../tags/physical-design.md)

## Links / 相关链接

- **Repository / 仓库：** [MCP server and agent skills](https://github.com/AuroralDiffraction/IIC-OSIC-MCP)
- **Source / 原始来源：** [Version history](https://github.com/AuroralDiffraction/IIC-OSIC-MCP/blob/main/CHANGELOG.md)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [AuroralDiffraction/IIC-OSIC-MCP](https://github.com/AuroralDiffraction/IIC-OSIC-MCP) | 1 | 2026-12-15T14:40:09Z | 2026-12-20T19:52:23Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

IIC-OSIC-MCP exposes a running IIC-OSIC-TOOLS container through a Python standard-library MCP server. Tools cover environment inspection, file access, command execution, detached jobs, images and GUI screenshots. The container supplies tools including ngspice, Magic, KLayout and LibreLane/OpenROAD with open PDKs.

Companion skills document analog sizing, simulation and post-layout verification, plus digital RTL-to-GDS workflows. The repository includes OTA and UART walkthroughs with project-maintainer reports. Reported flow completion and design metrics are maintainer claims. Operation requires a configured container, tools and the relevant PDKs.

The date follows the changelog entry for the generic MCP server version 2.0.0 on 10 December 2026. Earlier analog-skill versions are also described in the changelog.

## 简体中文

IIC-OSIC-MCP 使用 Python 标准库实现 MCP 服务，连接运行中的 IIC-OSIC-TOOLS 容器。接口覆盖环境检查、文件读写、命令执行、后台任务、图片查看与 GUI 截图。容器提供 ngspice、Magic、KLayout、LibreLane/OpenROAD 等工具与开放 PDK。

配套 Skills 说明模拟电路尺寸设计、仿真、版图后验证，以及数字 RTL 到 GDS 流程。仓库提供 OTA 与 UART 实例和维护者编写的报告。流程完成情况和设计指标来自项目维护者；运行需要配置相应容器、工具与 PDK。

日期采用更新日志记录的通用 MCP 服务 2.0.0 版本日期，即 2026 年 12 月 10 日。更新日志同时介绍了更早的模拟设计 Skill 版本。
