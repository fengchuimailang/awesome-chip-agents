# FormalPCell: Formal DRC Verification of Parameterized Layout Cells via Symbolic Interpretation and SMT Solving

<!-- metadata
{
  "id": "formalpcell",
  "title": "FormalPCell: Formal DRC Verification of Parameterized Layout Cells via Symbolic Interpretation and SMT Solving",
  "name": "FormalPCell",
  "direction": "verification-debugging",
  "date": "2027",
  "date_basis": "year-only",
  "tags": ["formal", "drc", "verification", "physical-design", "tool-use"],
  "types": ["paper"],
  "links": [
    {"label": "Author publication list (FormalPCell, ASP-DAC 2027)", "url": "https://lesliepy99.github.io/", "kind": "source"}
  ],
  "related": ["slayout", "theoremv", "chateda"],
  "also_in": ["physical-design"],
  "summary": [
    "Formally verifies that parameterized layout cells are DRC-clean for all allowed parameter values using symbolic interpretation and SMT solving.",
    "用符号解释与 SMT 求解，形式化验证参数化版图单元在所有允许参数取值下均满足 DRC。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2027
- **Date basis / 日期依据：** Publication / conference year only; first-public month not verified / 仅记录发表 / 会议年份；首次公开月份待核实
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Formal verification / 形式验证](../tags/formal.md) · [DRC / DRC](../tags/drc.md) · [Verification / 验证](../tags/verification.md) · [Physical design / 物理设计](../tags/physical-design.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Source / 原始来源：** [Author publication list (FormalPCell, ASP-DAC 2027)](https://lesliepy99.github.io/)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [SGLayout](../../resources/physical-design/slayout.md)
- [QiMeng-TheoremV](../../resources/verification-debugging/theoremv.md)
- [ChatEDA](../../resources/physical-design/chateda.md)
<!-- resource:end -->

## English

**FormalPCell** (ASP-DAC 2027; Yuhan Qin, Yuan Pu, Zhuolun He, Bei Yu) addresses a question that sampling-based DRC cannot settle: can a parameterized cell (PCell) be guaranteed to produce DRC-clean geometry for *every* allowed parameter value? Rather than checking many instantiated layouts, the work uses symbolic interpretation of the PCell's layout program together with SMT solving to reason over the full parameter space. It is listed as [C23 in the first author's publication list](http://lesliepy99.github.io/) (ASP-DAC, Tokyo, 25–28 Jan 2027).

The work appeared in the 2026 Future Chip Forum talk by Bei Yu on verification agents, presented as part of the team's "formal semantic intermediate layer × verification loop" line together with [ChatFCM](chatfcm.md) and [SGLayout](../physical-design/slayout.md). No public PDF or repository link was recorded in the forum slides; the author publication list is the currently verifiable primary source. Method details and experimental figures should be checked against the paper when it becomes available.

## 简体中文

**FormalPCell**（ASP-DAC 2027；秦雨涵、蒲渊、何卓伦、余备）回答一个基于抽样的 DRC 无法保证的问题：参数化单元（PCell）能否保证在*所有*允许的参数取值下都生成 DRC 干净的几何？该工作不逐一检查大量实例化版图，而是对 PCell 的版图程序做符号解释并结合 SMT 求解，在整个参数空间上推理。它列于[第一作者发表列表的 C23](http://lesliepy99.github.io/)（ASP-DAC，东京，2027 年 1 月 25–28 日）。

该工作在 2026 未来芯片论坛余备的验证智能体报告中介绍，与 [ChatFCM](chatfcm.md)、[SGLayout](../physical-design/slayout.md) 同属团队「形式化语义中间层 × 验证闭环」的研究路线。论坛幻灯片中未给出公开 PDF 或仓库链接，作者发表列表是目前可核实的一手来源；方法细节与实验数字有待论文公开后核对。
