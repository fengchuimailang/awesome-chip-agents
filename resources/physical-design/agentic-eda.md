# LLM Agents Can Beat Commercial EDA Tool from Scratch

<!-- metadata
{
  "id": "agentic-eda",
  "title": "LLM Agents Can Beat Commercial EDA Tool from Scratch",
  "name": "Agentic-EDA",
  "direction": "physical-design",
  "date": "2026-12-21",
  "date_basis": "source",
  "tags": ["physical-design", "ppa", "eda-flow", "tool-use", "evaluation"],
  "types": ["paper", "project"],
  "links": [
    {"label": "LLM Agents Can Beat Commercial EDA Tool from Scratch", "url": "https://arxiv.org/abs/2612.35488", "kind": "paper"},
    {"label": "Agentic-EDA tool code, layouts and evaluation artifacts", "url": "https://github.com/lamda-bbo/Agentic-EDA", "kind": "repository"}
  ],
  "related": [],
  "also_in": [],
  "summary": ["Uses an LLM agent to develop C++ physical-design tools from scratch, iterating on PPA and verification feedback across seven RISC-V designs at two process nodes.", "使用 LLM Agent 从零开发 C++ 物理设计工具，根据 PPA 与验证反馈迭代，在两个工艺节点的七个 RISC-V 设计上评测。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-21
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md) · [EDA workflows / EDA 流程](../tags/eda-flow.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [LLM Agents Can Beat Commercial EDA Tool from Scratch](https://arxiv.org/abs/2612.35488)
- **Repository / 仓库：** [Agentic-EDA tool code, layouts and evaluation artifacts](https://github.com/lamda-bbo/Agentic-EDA)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7253940324)
- **DOI：** [10.48550/arxiv.2612.35488](https://doi.org/10.48550/arxiv.2612.35488)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [lamda-bbo/Agentic-EDA](https://github.com/lamda-bbo/Agentic-EDA) | 92 | 2026-12-26T07:58:43Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

Agentic-EDA studies agents that implement placement and routing algorithms in C++ and refine them using external PPA and verification reports. The preprint was submitted on 21 December 2026. The authors report that GPT-6.3-Astra's tools outperform OpenROAD and a commercial flow on five PPA metrics across seven RISC-V designs at 45 nm and 7 nm. All 14 layouts pass the reported physical and electrical rule checks, and 12 meet setup timing. These results use the authors' evaluation protocol. The official repository provides the evolved tool, engineering guidance, final routed layouts and evaluation artifacts. Commercial EDA tools provide parasitic extraction, timing and power evaluation in the study. [Paper](https://arxiv.org/abs/2612.35488) · [Official repository](https://github.com/lamda-bbo/Agentic-EDA)

## 简体中文

Agentic-EDA 研究由 Agent 使用 C++ 实现布局布线算法，并根据外部 PPA 与验证报告迭代的方法。预印本于 2026 年 12 月 21 日提交。作者报告，GPT-6.3-Astra 开发的工具在 45 nm 与 7 nm 两个节点的七个 RISC-V 设计上，五项 PPA 指标均优于 OpenROAD 和所比较的商业流程。14 个版图全部通过所报告的物理与电气规则检查，其中 12 个满足 setup timing。以上结果采用作者的评测协议。官方仓库提供演化后的工具、工程指导、最终布线版图及评测材料。研究使用商业 EDA 工具进行寄生参数提取、时序与功耗评估。[论文](https://arxiv.org/abs/2612.35488) · [官方仓库](https://github.com/lamda-bbo/Agentic-EDA)
