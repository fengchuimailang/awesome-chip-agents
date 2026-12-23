# QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification

<!-- metadata
{
  "id": "theoremv",
  "title": "QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification",
  "name": "QiMeng-TheoremV",
  "direction": "verification-debugging",
  "date": "2026-11-27",
  "date_basis": "source",
  "tags": ["formal", "verification", "rtl", "multi-agent", "specification"],
  "types": ["paper"],
  "links": [
    {"label": "QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification", "url": "https://arxiv.org/abs/2611.36857", "kind": "paper"}
  ],
  "related": ["rtl-repair-framework", "specloop"],
  "also_in": ["rtl-generation"],
  "summary": [
    "Uses agent-proposed intermediate representations and Lean 4 proofs to establish end-to-end equivalence between large RTL designs and high-level references.",
    "结合 Agent 提出的中间表示与 Lean 4 证明，验证大型 RTL 设计和高级参考模型之间的端到端等价性。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-27
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Formal verification / 形式验证](../tags/formal.md) · [Verification / 验证](../tags/verification.md) · [RTL / RTL](../tags/rtl.md) · [Multi-agent / 多 Agent](../tags/multi-agent.md) · [Specifications / 规格推断](../tags/specification.md)

## Links / 相关链接

- **Paper / 论文：** [QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification](https://arxiv.org/abs/2611.36857)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241620260)
- **DOI：** [10.48550/arxiv.2611.36857](https://doi.org/10.48550/arxiv.2611.36857)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [RTL Repair Framework](../../resources/verification-debugging/rtl-repair-framework.md)
- [SpecLoop](../../resources/verification-debugging/specloop.md)
<!-- resource:end -->

## English

[QiMeng-TheoremV](https://arxiv.org/abs/2611.36857) is an agentic formal-verification framework for proving end-to-end functional equivalence between RTL and high-level reference models. An LLM agent proposes executable intermediate representations (Speculated IRs), which are filtered by differential simulation and revised using proof feedback. The framework compiles RTL into hierarchy-preserving Lean 4 state machines using a Yosys-based flow, then composes adjacent equivalence proofs.

The authors report proofs for XiangShan Fudian floating-point units, NVDLA CMAC, and PicoRV32 against the RISC-V Sail specification; they also report finding a FENCE-related specification violation in PicoRV32. These are claims and results from the preprint and are not independently verified here.

## 简体中文

[QiMeng-TheoremV](https://arxiv.org/abs/2611.36857) 是用于证明 RTL 与高级参考模型端到端功能等价性的 Agent 形式验证框架。LLM Agent 提出可执行的中间表示（Speculated IR），再通过差分仿真筛选，并依据证明反馈修改。框架基于 Yosys 流程将 RTL 转换为保留层次结构的 Lean 4 状态机，并组合相邻层级的等价性证明。

作者报告了对香山 Fudian 浮点单元、NVDLA CMAC，以及相对于 RISC-V Sail 规格的 PicoRV32 的证明结果；还报告发现了 PicoRV32 中与 FENCE 指令相关的规格违例。这些属于预印本报告的结果，本仓库未独立验证。
