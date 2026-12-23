# AssertLLM-Agent: From LLM-based Assertion Generation to Agentic Verification Improvement

<!-- metadata
{
  "id": "assertllm-agent",
  "title": "AssertLLM-Agent: From LLM-based Assertion Generation to Agentic Verification Improvement",
  "name": "AssertLLM-Agent",
  "direction": "verification-debugging",
  "date": "2026-12-08",
  "date_basis": "source",
  "tags": ["formal", "verification", "specification", "evaluation", "rtl"],
  "types": ["paper"],
  "links": [
    {"label": "AssertLLM-Agent paper", "url": "https://arxiv.org/abs/2612.12814", "kind": "paper"},
    {"label": "AssertLLM-Agent full text", "url": "https://arxiv.org/html/2612.12814", "kind": "source"}
  ],
  "related": ["hiersva", "afra", "layered-formal-guidance"],
  "also_in": [],
  "summary": [
    "Uses an iterative agentic workflow and trajectory-based skill learning to improve SystemVerilog assertion quality with formal, coverage, and mutation feedback.",
    "通过迭代式 Agent 工作流和基于轨迹的技能学习，利用形式验证、覆盖率与变异测试反馈提升 SystemVerilog 断言质量。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-08
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Formal verification / 形式验证](../tags/formal.md) · [Verification / 验证](../tags/verification.md) · [Specifications / 规格推断](../tags/specification.md) · [Evaluation / 评测](../tags/evaluation.md) · [RTL / RTL](../tags/rtl.md)

## Links / 相关链接

- **Paper / 论文：** [AssertLLM-Agent paper](https://arxiv.org/abs/2612.12814)
- **Source / 原始来源：** [AssertLLM-Agent full text](https://arxiv.org/html/2612.12814)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7249982948)
- **DOI：** [10.48550/arxiv.2612.12814](https://doi.org/10.48550/arxiv.2612.12814)
- **Fetched (UTC) / 采集时间：** 2026-12-14T06:14:59Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [HierSVA](../../resources/verification-debugging/hiersva.md)
- [AFRA](../../resources/verification-debugging/afra.md)
- [Layered Formal Guidance](../../resources/rtl-generation/layered-formal-guidance.md)
<!-- resource:end -->

## English

This HKUST, HKUST (Guangzhou), and Southeast University preprint extends AssertLLM. arXiv records submission on 8 December 2026 at 09:35:08 UTC. [Paper](https://arxiv.org/abs/2612.12814)

- The agent decomposes requirements into a testplan, generates SVA and cover properties, then uses JasperGold proof results, vacuity, coverage, and mutation feedback to refine them.
- Offline trajectory mining extracts reusable planning and assertion skills, including register update-and-hold checks and FSM verification. The reported libraries contain 38 testplan and 64 SVA skills. [Methods](https://arxiv.org/html/2612.12814#S5)

On 20 designs, specification-only generation achieves 84% FPV pass rate and 88% COI coverage. Iterative refinement with golden RTL achieves 100% pass rate, 95% COI coverage, 76% proof coverage, 73% formal coverage, and 92% mutation kill rate. These are author-reported averages under different input and feedback settings. The post-RTL task assumes a correct reference implementation for strengthening reusable verification properties. [Evaluation and task assumptions](https://arxiv.org/html/2612.12814#S4)

## 简体中文

该预印本由香港科技大学、香港科技大学（广州）与东南大学合作完成，是 AssertLLM 的扩展工作。arXiv 记录的投稿时间为 2026 年 12 月 8 日 09:35:08 UTC。[论文](https://arxiv.org/abs/2612.12814)

- Agent 将需求拆成验证计划，生成 SVA 与覆盖属性，再利用 JasperGold 证明结果、空真、覆盖率和变异测试反馈迭代改进。
- 离线挖掘验证轨迹，提取寄存器更新与保持检查、FSM 验证等可复用经验。论文报告了 38 个测试计划技能与 64 个 SVA 技能。[方法](https://arxiv.org/html/2612.12814#S5)

在 20 个设计上，仅输入规格的一次生成获得 84% FPV 通过率和 88% COI 覆盖率。提供黄金 RTL 并迭代精化后，通过率为 100%，COI、证明、形式覆盖率分别为 95%、76%、73%，变异检出率为 92%。这些是作者在不同输入和反馈条件下报告的平均值。后 RTL 任务假定参考实现正确，用于增强可复用验证属性。[评估与任务前提](https://arxiv.org/html/2612.12814#S4)
