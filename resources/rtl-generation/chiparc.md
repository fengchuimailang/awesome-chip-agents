# ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory

<!-- metadata
{
  "id": "chiparc",
  "title": "ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory",
  "name": "ChipArc",
  "direction": "rtl-generation",
  "date": "2026-11-27",
  "date_basis": "source",
  "tags": ["rtl", "generation", "verification", "multi-agent", "memory"],
  "types": ["paper"],
  "links": [
    {"label": "ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory", "url": "https://arxiv.org/abs/2611.37679", "kind": "paper"}
  ],
  "related": ["ace-rtl", "chipbench"],
  "also_in": ["verification-debugging"],
  "summary": [
    "Presents an auditable multi-agent RTL workflow that uses deterministic verification to gate candidate promotion and shared repair memory.",
    "提出可审计的多 Agent RTL 流程，以确定性验证控制候选采纳，并通过共享修复记忆复用经验。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-27
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [Multi-agent / 多 Agent](../tags/multi-agent.md) · [Memory / experience / 记忆与经验](../tags/memory.md)

## Links / 相关链接

- **Paper / 论文：** [ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory](https://arxiv.org/abs/2611.37679)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241627017)
- **DOI：** [10.48550/arxiv.2611.37679](https://doi.org/10.48550/arxiv.2611.37679)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [ACE-RTL](../../resources/rtl-generation/ace-rtl.md)
- [ChipBench](../../resources/rtl-generation/chipbench.md)
<!-- resource:end -->

## English

[ChipArc](https://arxiv.org/abs/2611.37679) is an auditable multi-agent framework for RTL generation, repair, and optimization. Models propose RTL changes and diagnose failures; a deterministic controller verifies each candidate and promotes only strictly verified improvements. Its shared memory stores bounded records of verified repair hypotheses, changes, and outcomes for reuse across tasks.

The preprint reports results on CVDP and ChipBench, and a physical-optimization case study on a GCD/RSA accelerator. On the 43 verifier-valid ChipBench generation tasks, the authors report a mean of 38 solved tasks, compared with 34 for ACE-RTL and 27 for MAGE. These are results reported by the paper; they have not been independently reproduced here.

## 简体中文

[ChipArc](https://arxiv.org/abs/2611.37679) 是用于 RTL 生成、修复和优化的可审计多 Agent 框架。模型提出 RTL 修改并诊断失败，确定性控制器负责验证候选方案，只采纳经验证且严格改进的结果。共享记忆保存经过验证的修复假设、修改和结果摘要，供不同任务复用。

预印本报告了 CVDP、ChipBench 上的评测，以及 GCD/RSA 加速器物理优化案例。在 ChipBench 的 43 个通过验证的生成任务上，作者报告平均解决 38 项；ACE-RTL 为 34 项，MAGE 为 27 项。以上为论文报告的结果，本仓库未独立复现。
