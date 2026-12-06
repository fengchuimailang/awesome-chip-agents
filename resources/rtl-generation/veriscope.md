# VeriScope: Measuring Verification-Ready Verilog Artifacts

<!-- metadata
{
  "id": "veriscope",
  "title": "VeriScope: Measuring Verification-Ready Verilog Artifacts",
  "name": "VeriScope",
  "direction": "rtl-generation",
  "date": "2026-12-01",
  "date_basis": "source",
  "tags": ["rtl", "benchmark", "dataset", "evaluation", "verification"],
  "types": ["paper", "benchmark"],
  "links": [
    {
      "label": "VeriScope: Measuring Verification-Ready Verilog Artifacts",
      "url": "https://arxiv.org/abs/2612.01356",
      "kind": "paper"
    },
    {
      "label": "VeriScope code and evaluation suite",
      "url": "https://github.com/zwpride/VeriScope",
      "kind": "repository"
    },
    {
      "label": "VeriScope dataset",
      "url": "https://huggingface.co/datasets/Multilingual-Multimodal-NLP/VeriScope",
      "kind": "source"
    }
  ],
  "related": ["turtle", "verilogeval", "chipbench"],
  "also_in": ["verification-debugging"],
  "summary": [
    "Benchmarks 568 Verilog tasks with functional execution plus RTL- and artifact-level review using waveform and circuit evidence.",
    "在 568 项 Verilog 任务上结合功能执行、RTL 分析以及波形和电路证据评测 RTL 产物。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-01
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Benchmark / 基准](../tags/benchmark.md) · [Dataset / 数据集](../tags/dataset.md) · [Evaluation / 评测](../tags/evaluation.md) · [Verification / 验证](../tags/verification.md)

## Links / 相关链接

- **Paper / 论文：** [VeriScope: Measuring Verification-Ready Verilog Artifacts](https://arxiv.org/abs/2612.01356)
- **Repository / 仓库：** [VeriScope code and evaluation suite](https://github.com/zwpride/VeriScope)
- **Source / 原始来源：** [VeriScope dataset](https://huggingface.co/datasets/Multilingual-Multimodal-NLP/VeriScope)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7242122452)
- **DOI：** [10.48550/arxiv.2612.01356](https://doi.org/10.48550/arxiv.2612.01356)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [zwpride/VeriScope](https://github.com/zwpride/VeriScope) | 1 | 2026-10-08T18:01:26Z | 2026-12-06T22:42:05Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [TuRTLe](../../resources/rtl-generation/turtle.md)
- [VerilogEval](../../resources/rtl-generation/verilogeval.md)
- [ChipBench](../../resources/rtl-generation/chipbench.md)
<!-- resource:end -->

## English

### Benchmarks and Datasets

[VeriScope](https://arxiv.org/abs/2612.01356) (2026-12-01, accepted to the NeurIPS 2026 Evaluations and Datasets Track) is a 568-problem benchmark and evaluation suite for verification-ready Verilog artifacts, including a 95-task L4+ slice. It combines functional execution with RTL- and artifact-level review using waveform and circuit evidence. The paper reports that 29.6% of L3-L4+ simulation-passing submissions still score below 6 on artifact review, with a manual sample attributing most disagreements to testbench coverage gaps. The authors release the [evaluation code](https://github.com/zwpride/VeriScope) and [dataset](https://huggingface.co/datasets/Multilingual-Multimodal-NLP/VeriScope).

## 简体中文

### 基准与数据集

[VeriScope](https://arxiv.org/abs/2612.01356)（2026-12-01，已被 NeurIPS 2026 Evaluations and Datasets Track 接收）是一个包含 568 项任务的 Verification-ready Verilog 产物基准与评测套件，其中包括 95 项 L4+ 任务。它将功能执行与 RTL 及产物级审查结合起来，并使用波形和电路证据。论文报告，在 L3-L4+ 中有 29.6% 已通过仿真的提交在产物审查中得分低于 6；人工抽样显示，多数差异来自测试平台覆盖缺口。作者公开了[评测代码](https://github.com/zwpride/VeriScope)和[数据集](https://huggingface.co/datasets/Multilingual-Multimodal-NLP/VeriScope)。
