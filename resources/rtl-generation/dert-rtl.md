# DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation

<!-- metadata
{
  "id": "dert-rtl",
  "title": "DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation",
  "name": "DeRTL",
  "direction": "rtl-generation",
  "date": "2026-12",
  "date_basis": "arxiv-month",
  "tags": [
    "rtl",
    "generation",
    "verification",
    "formal",
    "debugging"
  ],
  "types": [
    "paper"
  ],
  "links": [
    {
      "label": "DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation",
      "url": "https://arxiv.org/abs/2612.40697",
      "kind": "paper"
    }
  ],
  "related": [],
  "also_in": [
    "verification-debugging"
  ],
  "summary": [
    "An agentic RTL generation approach that separates design reasoning from implementation and uses contracts, executable models, and cycle-level comparison for validation.",
    "一种将设计推理与实现分离的 RTL 生成方法，并通过契约、可执行模型和周期级比较进行验证。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [Formal verification / 形式验证](../tags/formal.md) · [Debugging / 调试](../tags/debugging.md)

## Links / 相关链接

- **Paper / 论文：** [DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation](https://arxiv.org/abs/2612.40697)

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

DeRTL separates design reasoning from RTL implementation. Its workflow uses structural, protocol, and functional contracts, then validates generated designs with executable reference models, protocol-constrained tests, cycle-level intermediate-representation comparison, and fault localization. The paper reports results on multi-module ChipVerilog tasks. Reported pass@5 results and baselines are specific to the authors' experimental setup.

## 简体中文

DeRTL 将设计推理与 RTL 实现分开。其流程先使用结构、协议和功能契约，再通过可执行参考模型、协议约束测试、周期级中间表示比较和故障定位来验证生成设计。论文报告了多模块 ChipVerilog 任务上的结果；其中 pass@5 与基线数据均对应作者的实验设置。
