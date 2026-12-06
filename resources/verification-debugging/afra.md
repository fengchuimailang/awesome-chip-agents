# From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions

<!-- metadata
{
  "id": "afra",
  "title": "From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions",
  "name": "AFRA",
  "direction": "verification-debugging",
  "date": "2026-11-25",
  "date_basis": "source",
  "tags": ["formal", "verification", "rtl", "evaluation"],
  "types": ["paper"],
  "links": [
    {"label": "From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions", "url": "https://arxiv.org/abs/2611.35233", "kind": "paper"}
  ],
  "related": ["rtl-repair-framework", "specloop"],
  "also_in": ["rtl-generation"],
  "summary": [
    "Introduces AFRA, an agentic framework that builds helper assertions and uses proof-graph progress feedback to close difficult RTL proofs.",
    "提出 AFRA Agent 框架，通过构造辅助断言并利用证明图进度反馈，完成复杂 RTL 证明。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-25
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Formal verification / 形式验证](../tags/formal.md) · [Verification / 验证](../tags/verification.md) · [RTL / RTL](../tags/rtl.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions](https://arxiv.org/abs/2611.35233)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241585331)
- **DOI：** [10.48550/arxiv.2611.35233](https://doi.org/10.48550/arxiv.2611.35233)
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

[AFRA](https://arxiv.org/abs/2611.35233) addresses RTL formal-verification tasks where target properties remain unresolved because the proof engine needs design-specific helper assertions. Its agentic flow combines behavioral modeling, spurious-loop search, and a proof-graph progress measure used to train a customized model. The framework proposes helper assertions while a formal engine checks them and returns proof feedback.

Across 587 target properties from 13 design families, the authors report proving 80.5% on average, compared with 36.4% for the strongest baseline. They also report proving all 104 targets for one 68.4K-line production design. These are preprint results, not independently reproduced evaluations.

## 简体中文

[AFRA](https://arxiv.org/abs/2611.35233) 面向目标属性难以证明、需要针对设计构造辅助断言的 RTL 形式验证任务。其 Agent 流程结合行为建模、伪循环搜索，以及用于训练定制模型的证明图进度度量；Agent 提出辅助断言后，由形式验证引擎检查并反馈证明结果。

在来自 13 个设计系列的 587 个目标属性上，作者报告平均证明率为 80.5%，最强基线为 36.4%；对于一个 6.84 万行的生产设计，作者报告证明了全部 104 个目标。这些是预印本报告的结果，尚未在此独立复现。
