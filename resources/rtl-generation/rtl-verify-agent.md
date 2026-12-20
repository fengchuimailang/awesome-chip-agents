# RTL Verify Agent

<!-- metadata
{
  "id": "rtl-verify-agent",
  "title": "RTL Verify Agent",
  "name": "RTL Verify Agent",
  "direction": "rtl-generation",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["rtl", "generation", "verification", "fpga", "tool-use"],
  "types": ["project", "platform"],
  "links": [
    {"label": "Agent implementation and evaluation artifacts", "url": "https://github.com/eisenshurei/rtl-verify-agent", "kind": "repository"},
    {"label": "Version 1.0.0 release", "url": "https://github.com/eisenshurei/rtl-verify-agent/releases/tag/v1.0.0", "kind": "source"}
  ],
  "related": ["verilogeval", "autochip"],
  "also_in": ["verification-debugging"],
  "summary": ["Generates Verilog and SystemVerilog offline and iterates using interface checks, Vivado lint, differential simulation and synthesis.", "离线生成 Verilog 和 SystemVerilog，并利用接口检查、Vivado lint、差分仿真和综合反馈迭代修正。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [FPGA / FPGA](../tags/fpga.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Repository / 仓库：** [Agent implementation and evaluation artifacts](https://github.com/eisenshurei/rtl-verify-agent)
- **Source / 原始来源：** [Version 1.0.0 release](https://github.com/eisenshurei/rtl-verify-agent/releases/tag/v1.0.0)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [eisenshurei/rtl-verify-agent](https://github.com/eisenshurei/rtl-verify-agent) | 0 | 2026-12-15T22:05:18Z | 2026-12-20T19:52:23Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [VerilogEval](../../resources/rtl-generation/verilogeval.md)
- [AutoChip](../../resources/rtl-generation/autochip.md)
<!-- resource:end -->

## English

RTL Verify Agent was developed for the AMD FPGA Local Agent Track of the 2026 National Embedded Chip & System Design Competition. Its feedback loop uses a local quantized Qwen3-Coder model and proceeds through interface checks, Vivado lint, differential simulation and synthesis. The first public release, v1.0.0, appeared on 15 December 2026 UTC.

The authors report a pass@1 of 67.3% across 156 VerilogEval v2 specification-to-RTL tasks, compared with 50.4% for a single-shot baseline using the same model and hardware. They also document functional mismatches that the self-generated differential tests missed.

## 简体中文

RTL Verify Agent 为 2026 年全国大学生嵌入式芯片与系统设计竞赛 AMD FPGA 本地 Agent 赛道开发。它使用本地量化的 Qwen3-Coder 模型，依次利用接口检查、Vivado lint、差分仿真和综合结果迭代修正。首个公开版本 v1.0.0 于 2026 年 12 月 15 日（UTC）发布。

作者报告，在 VerilogEval v2 的 156 项规格到 RTL 任务上，pass@1 为 67.3%，同一模型和硬件上的单次生成基线为 50.4%。项目也记录了自生成差分测试漏检的功能错误。
