# pcb-router

<!-- metadata
{
  "id": "pcb-router",
  "title": "pcb-router",
  "name": "pcb-router",
  "direction": "board-system-design",
  "date": "2026-12-07",
  "date_basis": "source",
  "tags": [
    "board",
    "physical-design",
    "tool-use",
    "drc",
    "fpga"
  ],
  "types": [
    "project",
    "platform"
  ],
  "links": [
    {
      "label": "GitHub repository and documentation",
      "url": "https://github.com/embeddedci-com/pcb-router",
      "kind": "repository"
    },
    {
      "label": "Version 0.1.0 alpha release",
      "url": "https://github.com/embeddedci-com/pcb-router/releases/tag/v0.1.0a1",
      "kind": "source"
    }
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "Provides an agent-driven KiCad routing loop for BGA escape, FPGA pin swaps and bus routing, with KiCad DRC checks.",
    "提供 Agent 驱动的 KiCad 布线循环，处理 BGA 扇出、FPGA 引脚交换和总线布线，并以 KiCad DRC 检查结果。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-07
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** Board, Packaging and System Design / 板级、封装与系统设计
- **Tags / 标签：** [Board / PCB / 板级 / PCB](../tags/board.md) · [Physical design / 物理设计](../tags/physical-design.md) · [Tool use / 工具调用](../tags/tool-use.md) · [DRC / DRC](../tags/drc.md) · [FPGA / FPGA](../tags/fpga.md)

## Links / 相关链接

- **Repository / 仓库：** [GitHub repository and documentation](https://github.com/embeddedci-com/pcb-router)
- **Source / 原始来源：** [Version 0.1.0 alpha release](https://github.com/embeddedci-com/pcb-router/releases/tag/v0.1.0a1)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [embeddedci-com/pcb-router](https://github.com/embeddedci-com/pcb-router) | 72 | 2026-12-11T19:48:49Z | 2026-12-14T06:13:41Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

pcb-router is an agent-driven KiCad PCB routing project. Its alpha release supports BGA escape routing, bus routing, FPGA pin swaps and iterative routing checked by KiCad DRC. The project states that routing may remain incomplete on dense boards and asks users to review pin changes and run their own DRC. It is an early implementation with a KiCad 10 requirement.

## 简体中文

pcb-router 是面向 KiCad PCB 的 Agent 驱动布线项目。Alpha 版支持 BGA 扇出、总线布线、FPGA 引脚交换及由 KiCad DRC 检查的迭代布线。项目说明，密集板卡可能仍无法完成全部连线，用户需检查引脚变更并自行运行 DRC。该实现处于早期阶段，要求 KiCad 10。
