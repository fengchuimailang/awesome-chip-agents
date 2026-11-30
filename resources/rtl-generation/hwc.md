# hwc — an AI compiler for the physical world

<!-- metadata
{
  "id": "hwc",
  "title": "hwc — an AI compiler for the physical world",
  "name": "hwc",
  "direction": "rtl-generation",
  "date": "2026-11-29",
  "date_basis": "source",
  "tags": ["rtl", "generation", "verification", "tool-use", "ppa"],
  "types": ["project", "platform"],
  "links": [
    {"label": "Implementation and examples", "url": "https://github.com/NotAzie/hwc", "kind": "repository"},
    {"label": "Initial public release commit", "url": "https://github.com/NotAzie/hwc/commit/d3389841de6bafe72eb78b98a2d2568ef983beb0", "kind": "source"}
  ],
  "related": [],
  "also_in": ["verification-debugging"],
  "summary": [
    "Generates RTL from typed specifications and iterates on simulation and synthesis feedback, retaining optimizations only after renewed acceptance checks.",
    "从类型化规格生成 RTL，根据仿真与综合反馈迭代修复，并在重新通过验收后保留优化结果。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-29
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目; Tool / platform / 工具 / 平台
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [Tool use / 工具调用](../tags/tool-use.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md)

## Links / 相关链接

- **Repository / 仓库：** [Implementation and examples](https://github.com/NotAzie/hwc)
- **Source / 原始来源：** [Initial public release commit](https://github.com/NotAzie/hwc/commit/d3389841de6bafe72eb78b98a2d2568ef983beb0)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [NotAzie/hwc](https://github.com/NotAzie/hwc) | 0 | 2026-11-29T19:47:06Z | 2026-11-30T01:27:46Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

[hwc](https://github.com/NotAzie/hwc) has an [initial public release commit](https://github.com/NotAzie/hwc/commit/d3389841de6bafe72eb78b98a2d2568ef983beb0) dated **2026-11-29 UTC**. It turns typed YAML specifications into RTL through an LLM generation, tool-checking and repair loop. The RTL pipeline uses Icarus Verilog, Yosys and Verilator for interface checks, simulation, synthesis and post-synthesis simulation. Candidate optimizations must pass the checks again, including acceptance tests with hidden seeds. The repository includes source, examples and tests, plus an additional PCB domain using atopile and KiCad.

This is an early tool project. Its RTL reference model is also LLM-authored, though generated separately from the candidate and checked against supplied vectors. Simulation does not establish formal correctness. Static timing analysis is not implemented, and the optional OpenLane stage is untested; do not interpret the pipeline as demonstrated timing closure or tapeout readiness.

## 简体中文

[hwc](https://github.com/NotAzie/hwc) 的[首次公开发布提交](https://github.com/NotAzie/hwc/commit/d3389841de6bafe72eb78b98a2d2568ef983beb0)日期为 **2026-11-29 UTC**。它将类型化 YAML 规格送入 LLM 生成、工具检查与修复循环，产出 RTL。RTL 流程使用 Icarus Verilog、Yosys 和 Verilator 完成接口检查、仿真、综合与综合后仿真；优化候选需重新通过检查，包括使用隐藏随机种子的验收测试。仓库提供源码、示例与测试，另有基于 atopile 和 KiCad 的 PCB 分支。

这是早期工具项目。RTL 参考模型同样由 LLM 编写，虽与候选设计分开生成并使用给定测试向量检查，仿真仍不构成形式正确性证明。项目尚未实现静态时序分析，可选 OpenLane 阶段也未经测试；不能将此流程解读为已展示时序收敛或可直接流片。
