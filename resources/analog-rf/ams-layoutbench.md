# AMS-LayoutBench: Graded Physical Verification and Mismatch-Aware Evaluation of LLM Agents for Analog and Mixed-Signal Circuit Layout

<!-- metadata
{
  "id": "ams-layoutbench",
  "title": "AMS-LayoutBench: Graded Physical Verification and Mismatch-Aware Evaluation of LLM Agents for Analog and Mixed-Signal Circuit Layout",
  "name": "AMS-LayoutBench",
  "direction": "analog-rf",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["analog-rf", "physical-design", "drc", "benchmark", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "AMS-LayoutBench paper", "url": "https://arxiv.org/abs/2612.24915", "kind": "paper"}
  ],
  "related": ["long-horizon-analog-design-bench"],
  "also_in": ["physical-design"],
  "summary": ["Evaluates agent-generated layouts for 18 SKY130 analog and mixed-signal circuits with graded DRC/LVS and mismatch-aware post-layout simulation.", "通过分级 DRC/LVS 和考虑失配的版图后仿真，评测 Agent 为 18 个 SKY130 模拟与混合信号电路生成版图的能力。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Physical design / 物理设计](../tags/physical-design.md) · [DRC / DRC](../tags/drc.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [AMS-LayoutBench paper](https://arxiv.org/abs/2612.24915)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252595810)
- **DOI：** [10.48550/arxiv.2612.24915](https://doi.org/10.48550/arxiv.2612.24915)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [Long-Horizon Analog Design Bench](../../resources/analog-rf/long-horizon-analog-design-bench.md)
<!-- resource:end -->

## English

AMS-LayoutBench fixes the netlists of 18 SKY130 analog and mixed-signal circuits to evaluate layout decisions. Its verifier scores design-rule compliance at individual locations and connectivity on extracted circuit graphs. Physically valid layouts proceed to post-layout simulation with local device mismatch and spatial gradients.

Across 216 attempts by four agents, the authors report that 39 of the 77 layouts passing nominal functional checks also passed under mismatch. The paper describes the task inventory, verification protocol and controlled repair experiments. The preprint was submitted on 15 December 2026 and appeared in the 16 December arXiv announcement.

## 简体中文

AMS-LayoutBench 固定 18 个 SKY130 模拟与混合信号电路的网表，以评测版图决策。验证器对各位置的设计规则符合性和提取电路图的连通性进行分级评分。通过物理验证的版图继续进行包含局部器件失配与空间梯度的版图后仿真。

作者报告，在四个 Agent 的 216 次尝试中，77 个通过标称功能检查的版图有 39 个同时通过失配检查。论文介绍了任务清单、验证协议和受控修复实验。预印本于 2026 年 12 月 15 日提交，并列入 12 月 16 日的 arXiv 公告。
