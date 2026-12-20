# The Model Draws, the Tools Decide: A Fully Open-Source, AI-Driven Extension of the 130nm IHP SG13G2 PDK

<!-- metadata
{
  "id": "aion",
  "title": "The Model Draws, the Tools Decide: A Fully Open-Source, AI-Driven Extension of the 130nm IHP SG13G2 PDK",
  "name": "AION",
  "direction": "physical-design",
  "date": "2026-12-07",
  "date_basis": "source",
  "tags": [
    "physical-design",
    "eda-flow",
    "ppa",
    "evaluation",
    "tool-use"
  ],
  "types": [
    "paper",
    "project"
  ],
  "links": [
    {
      "label": "Paper",
      "url": "https://arxiv.org/abs/2612.07261",
      "kind": "paper"
    },
    {
      "label": "AION framework",
      "url": "https://github.com/esl-epfl/aion_framework",
      "kind": "repository"
    }
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "Extends the IHP SG13G2 standard-cell library with LLM-drawn, design-specific cells accepted only after formal, DRC, LVS and routability checks.",
    "利用 LLM 绘制面向设计的 IHP SG13G2 标准单元，并通过形式验证、DRC、LVS 与可布线性检查后才纳入单元库。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-07
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [Evaluation / 评测](../tags/evaluation.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Paper / 论文：** [Paper](https://arxiv.org/abs/2612.07261)
- **Repository / 仓库：** [AION framework](https://github.com/esl-epfl/aion_framework)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7247340490)
- **DOI：** [10.48550/arxiv.2612.07261](https://doi.org/10.48550/arxiv.2612.07261)
- **Fetched (UTC) / 采集时间：** 2026-12-14T06:14:59Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [esl-epfl/aion_framework](https://github.com/esl-epfl/aion_framework) | 8 | 2026-12-13T11:41:06Z | 2026-12-20T19:52:23Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

AION extends the IHP SG13G2 130 nm PDK with standard cells derived from a target design. An LLM writes layout generators over correct-by-construction primitives, while formal equivalence, DRC, LVS, routability, characterization and comparison against replaced cells gate acceptance. The preprint reports area and routed-wirelength reductions on a posit ALU, RISC-V core and SHA-256 core. The paper appeared in the 7 December 2026 arXiv announcement; its submission history records 4 December.

## 简体中文

AION 面向 IHP SG13G2 130 nm PDK，依据目标设计扩展标准单元库。LLM 基于构造正确的原语编写版图生成器，单元须经过形式等价检查、DRC、LVS、可布线性检查、特性表征，并优于被替换单元才会被采纳。预印本报告了在 posit ALU、RISC-V 核和 SHA-256 核上的面积及布线长度改善。论文列入 2026 年 12 月 7 日的 arXiv 新刊，投稿记录日期为 12 月 4 日。
