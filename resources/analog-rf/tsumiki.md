# TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall

<!-- metadata
{
  "id": "tsumiki",
  "title": "TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall",
  "name": "TSUMIKI",
  "direction": "analog-rf",
  "date": "2026-12-02",
  "date_basis": "source",
  "tags": ["analog-rf", "physical-design", "tool-use", "benchmark", "evaluation"],
  "types": ["paper", "project", "benchmark"],
  "links": [
    {
      "label": "TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall",
      "url": "https://arxiv.org/abs/2612.03056",
      "kind": "paper"
    },
    {
      "label": "TSUMIKI layout compiler and verifier",
      "url": "https://github.com/Keio-CSG/tsumiki",
      "kind": "repository"
    },
    {
      "label": "TSUMIKI project, models and demonstrations",
      "url": "https://keio-csg.github.io/tsumiki/",
      "kind": "source"
    },
    {
      "label": "TSUMIKI SKY130 evaluation benchmark",
      "url": "https://huggingface.co/datasets/keio-csg/tsumiki-sky130-bench",
      "kind": "source"
    }
  ],
  "related": [],
  "also_in": ["physical-design"],
  "summary": [
    "Generates analog layout intent with local open-weight LLMs, then compiles and verifies GDS through DRC, LVS and post-layout simulation.",
    "使用本地开源权重 LLM 生成模拟版图意图，经编译生成 GDS，并通过 DRC、LVS 和版图后仿真迭代验证。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-02
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Physical design / 物理设计](../tags/physical-design.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall](https://arxiv.org/abs/2612.03056)
- **Repository / 仓库：** [TSUMIKI layout compiler and verifier](https://github.com/Keio-CSG/tsumiki)
- **Source / 原始来源：** [TSUMIKI project, models and demonstrations](https://keio-csg.github.io/tsumiki/)
- **Source / 原始来源：** [TSUMIKI SKY130 evaluation benchmark](https://huggingface.co/datasets/keio-csg/tsumiki-sky130-bench)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7242346233)
- **DOI：** [10.48550/arxiv.2612.03056](https://doi.org/10.48550/arxiv.2612.03056)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [Keio-CSG/tsumiki](https://github.com/Keio-CSG/tsumiki) | 21 | 2026-12-06T22:18:53Z | 2026-12-06T22:42:05Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

### Papers, Projects and Benchmarks

TSUMIKI (2026-12-02) uses local open-weight LLMs to write short Python programs expressing analog layout intent. A deterministic compiler and router generate GDS, and an independent verifier supplies DRC, LVS, analog-constraint and post-layout simulation feedback. The authors report that a fine-tuned 27B model solves 155 of 164 held-out SKY130 leaf blocks within four verifier-guided runs. They also report transfer to commercial 65-nm and 16-nm processes by changing the compiler backend. Public artifacts include the implementation, 9B/27B LoRA models and a 195-task SKY130 benchmark. Results are reported by the authors in the preprint. [Paper](https://arxiv.org/abs/2612.03056) · [Project and artifacts](https://keio-csg.github.io/tsumiki/)

## 简体中文

### 论文、项目与基准

TSUMIKI（2026-12-02）使用本地开源权重 LLM 编写表达模拟版图意图的简短 Python 程序，由确定性编译器和布线器生成 GDS，再通过独立验证器提供 DRC、LVS、模拟约束和版图后仿真反馈。作者报告，微调后的 27B 模型在四次验证引导的运行内完成了 164 个留出 SKY130 叶级模块中的 155 个，并通过更换编译器后端迁移至商用 65 nm 和 16 nm 工艺。公开材料包括实现、9B/27B LoRA 模型和包含 195 项任务的 SKY130 基准。上述结果来自作者的预印本报告。[论文](https://arxiv.org/abs/2612.03056) · [项目与公开材料](https://keio-csg.github.io/tsumiki/)
