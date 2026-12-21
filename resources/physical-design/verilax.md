# Verilax: Agentic System and Circuit Design Framework with the Normative Description Format

<!-- metadata
{
  "id": "verilax",
  "title": "Verilax: Agentic System and Circuit Design Framework with the Normative Description Format",
  "name": "Verilax / NDF",
  "direction": "physical-design",
  "date": "2026-12-03",
  "date_basis": "source",
  "tags": ["eda-flow", "specification", "tool-use", "infrastructure"],
  "types": ["project"],
  "links": [
    {"label": "Verilax framework implementation", "url": "https://github.com/huawei-csl/verilax", "kind": "repository"},
    {"label": "NDF format specification", "url": "https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md", "kind": "source"}
  ],
  "related": ["rtlscout", "optilean"],
  "also_in": ["agent-infrastructure"],
  "summary": [
    "Open agentic flow that carries a Normative Description Format intent tree through RTL and place-and-route to GDS, reporting every verification gap.",
    "开放智能体流程将 NDF 意图规范树经 RTL 与布局布线推进到 GDS，并如实报告每一个验证缺口。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-03
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Specifications / 规格推断](../tags/specification.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Infrastructure / 基础设施](../tags/infrastructure.md)

## Links / 相关链接

- **Repository / 仓库：** [Verilax framework implementation](https://github.com/huawei-csl/verilax)
- **Source / 原始来源：** [NDF format specification](https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [huawei-csl/verilax](https://github.com/huawei-csl/verilax) | 2 | 2026-12-18T05:05:39Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [RTLScout](../../resources/rtl-generation/rtlscout.md)
- [OptiLean](../../resources/verification-debugging/optilean.md)
<!-- resource:end -->

## English

[Verilax](https://github.com/huawei-csl/verilax) is Huawei's open agentic system-and-circuit design framework: a hardware design written as a normative description, and the flow that takes one of those to GDS. A design starts as an [NDF (Normative Description Format)](https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md) tree — numbered clauses with typed metadata, RFC-2119 keywords, a refinement ladder from intent (L0) to mechanism (L3), explicit provenance for every borrowed fact, and explicit holes where nothing has been decided yet. The tree is not documentation of the design; it is the design, in a form that can be cited, refined, contradicted and checked. `scripts/flow.sh` carries such a tree through implementation, a verification harness, Verilog, a gate netlist and a routed GDS, producing a report of what each stage actually measured and what it did not.

The repository emphasizes honest reporting: a gap is reported, never skipped; `n/a` (not needed) and `unserved` (owed but unavailable) are distinct verdicts; every published figure names the commit and run that measured it, and figures not reproducible on `main` are withheld. The bundled `fir` example reaches a routed ASAP7 layout at a 250 ps clock period with +15 ps setup slack and 453 µm² area, while its signoff verdict remains PARTIAL (library-cell DRC violations open, LVS unsupported because ASAP7 in ORFS ships no LVS deck). These are measurements on a predictive PDK, not signoff-quality results. Ten designs exercise three modes: clauses that are the design (fir, rv32i, aes, jpegdec, h264, ringnoc), projections of designs other people own (cva6-ara, xiangshan, PULP benchmarks), and re-derivation of a published design from its paper alone (mempool). The flow uses pyCircuit, Spire HDL, Yosys, OpenROAD-flow-scripts with ASAP7, KLayout and Verilator; NDF-to-implementation generators start a coding agent with edit rights and a curated shell allowlist, looping until a gate passes, and the repository ships agent operating skills. The GitHub repository was created on 3 December 2026.

## 简体中文

[Verilax](https://github.com/huawei-csl/verilax) 是华为开放的智能体系统与电路设计框架：把硬件设计写成规范式描述，并提供将其推进到 GDS 的流程。设计以 [NDF（Normative Description Format，规范描述格式）](https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md)树为起点——带编号的条款、类型化元数据、RFC-2119 关键词、从意图（L0）到机制（L3）的精化梯、每条借用事实的显式出处，以及尚未决定之处的显式空洞。这棵树不是设计的文档，它就是设计本身，可被引用、精化、反驳和检查。`scripts/flow.sh` 将这样的树依次推进到实现、验证 harness、Verilog、门级网表和布线后 GDS，并生成「每阶段实测了什么、没测什么」的报告。

仓库强调诚实报告：缺口只报告、绝不跳过；`n/a`（不需要）与 `unserved`（欠着但无法提供）是不同结论；每个公布数字都标注测量它的 commit 与 run，main 上复现不出的数字不予引用。内置 fir 示例在 ASAP7 上达到布线后 250 ps 时钟周期、+15 ps 建立时间裕量、453 µm² 面积，但签核结论仍为 PARTIAL（库单元 DRC 违例未闭合，LVS unsupported 因 ORFS 的 ASAP7 不带 LVS deck）。这些是预测 PDK 上的测量，不是签核级结果。十个设计覆盖三种模式：条款即设计（fir、rv32i、aes、jpegdec、h264、ringnoc）、投影他人拥有的设计（cva6-ara、xiangshan、PULP 基准），以及仅凭论文重新推导已发表设计（mempool）。流程使用 pyCircuit、Spire HDL、Yosys、OpenROAD-flow-scripts + ASAP7、KLayout 与 Verilator；NDF 到实现的生成器会启动具有编辑权和受限 shell 白名单的编码智能体，循环直至通过门禁，仓库并附带智能体操作技能。GitHub 仓库创建于 2026 年 12 月 3 日。
