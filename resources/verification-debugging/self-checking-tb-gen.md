# self-checking_tb_gen

<!-- metadata
{
  "id": "self-checking-tb-gen",
  "title": "self-checking_tb_gen",
  "name": "self-checking_tb_gen",
  "direction": "verification-debugging",
  "date": "2026-12-06",
  "date_basis": "source",
  "tags": [
    "testbench",
    "verification",
    "simulation",
    "evaluation"
  ],
  "types": [
    "project"
  ],
  "links": [
    {
      "label": "GitHub repository",
      "url": "https://github.com/JaivardhanJain/self-checking_tb_gen",
      "kind": "repository"
    }
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "Generates self-checking Verilog testbenches with an LLM, simulator-guided repair and mutation-based test-quality scoring.",
    "用 LLM 生成自检 Verilog 测试平台，通过仿真反馈修复，并以变异测试衡量测试质量。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-06
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Testbench / 测试平台](../tags/testbench.md) · [Verification / 验证](../tags/verification.md) · [Simulation / 仿真](../tags/simulation.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Repository / 仓库：** [GitHub repository](https://github.com/JaivardhanJain/self-checking_tb_gen)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [JaivardhanJain/self-checking_tb_gen](https://github.com/JaivardhanJain/self-checking_tb_gen) | 0 | 2026-12-06T21:05:44Z | 2026-12-14T06:13:41Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

This project generates self-checking Verilog testbenches from problem specifications and port lists, runs them with Icarus Verilog, and iteratively repairs failures. It uses mutation testing to measure whether tests detect injected RTL bugs. The repository includes 28 HDLBits problems and offline tests for the harness. The project was created on GitHub on 6 December 2026.

## 简体中文

该项目根据问题规格和端口列表生成自检 Verilog 测试平台，使用 Icarus Verilog 运行，并迭代修复失败项。它通过变异测试评估测试是否能发现注入 RTL 的缺陷。仓库含 28 个 HDLBits 问题及无需模型/API 的离线测试。GitHub 仓库创建于 2026 年 12 月 6 日。
