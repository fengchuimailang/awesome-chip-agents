# AIChipBench: Benchmarking LLM Agents for Automated AI Accelerator Design

<!-- metadata
{
  "id": "aichipbench",
  "title": "AIChipBench: Benchmarking LLM Agents for Automated AI Accelerator Design",
  "name": "AIChipBench",
  "direction": "rtl-generation",
  "date": "2026-11-24",
  "date_basis": "source",
  "tags": ["benchmark", "evaluation", "rtl", "verification", "ppa"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "Original paper", "url": "https://arxiv.org/abs/2611.33093", "kind": "paper"},
    {"label": "Full text: task protocol and evaluation limits", "url": "https://arxiv.org/html/2611.33093v1", "kind": "source"},
    {"label": "Author project repository: documentation and result assets", "url": "https://github.com/frontiereval/AIChipBench", "kind": "repository"}
  ],
  "related": ["chipbench", "cvdp"],
  "also_in": ["verification-debugging"],
  "summary": [
    "Evaluates agents building and optimizing decoder RTL, with checks of stored state, unseen token sequences, resets and memory stalls.",
    "评测 Agent 构建与优化解码器 RTL 的能力，检查内部存储状态、未见 token 序列、复位与存储停顿。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-11-24
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md) · [RTL / RTL](../tags/rtl.md) · [Verification / 验证](../tags/verification.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md)

## Links / 相关链接

- **Paper / 论文：** [Original paper](https://arxiv.org/abs/2611.33093)
- **Source / 原始来源：** [Full text: task protocol and evaluation limits](https://arxiv.org/html/2611.33093v1)
- **Repository / 仓库：** [Author project repository: documentation and result assets](https://github.com/frontiereval/AIChipBench)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7239830798)
- **DOI：** [10.48550/arxiv.2611.33093](https://doi.org/10.48550/arxiv.2611.33093)
- **Fetched (UTC) / 采集时间：** 2026-11-30T01:27:47Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [frontiereval/AIChipBench](https://github.com/frontiereval/AIChipBench) | 5 | 2026-11-25T23:15:04Z | 2026-11-30T01:27:46Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [ChipBench](../../resources/rtl-generation/chipbench.md)
- [CVDP](../../resources/rtl-generation/cvdp.md)
<!-- resource:end -->

## English

[AIChipBench](https://arxiv.org/abs/2611.33093), first submitted on **2026-11-24**, evaluates coding agents implementing quantized language-model decoders in synthesizable RTL. An executable integer reference specifies both outputs and stored state. The correctness track grades frozen designs on held-out sequences, resets, memory stalls and synthesis; the PPA track asks agents to accelerate a correct design under a tight area allowance.

The paper reports that feedback locating the first state mismatch improves acceptance over output-only feedback. Passing development tests remains insufficient: 45 of 69 accepted designs fail when regraded on new sequences and conditions within the original 32-step horizon. Tasks fix the module structure, and agents do not perform placement and routing themselves; backend implementation results should be read separately from agent capabilities. The [full protocol](https://arxiv.org/html/2611.33093v1) describes the evaluation; the [author repository](https://github.com/frontiereval/AIChipBench) currently provides project documentation and result assets.

## 简体中文

[AIChipBench](https://arxiv.org/abs/2611.33093) 首次提交于 **2026-11-24**，评测编码 Agent 以可综合 RTL 实现量化语言模型解码器的能力。可执行整数参考模型同时规定输出和内部存储状态。正确性轨道在设计冻结后检查未见序列、复位、存储停顿及综合；PPA 轨道要求在严格面积限制下加速已有正确设计。

论文报告，定位首次状态偏差的反馈比仅提供输出错误更能提高验收通过率。但通过开发测试仍不充分：69 个已验收设计中有 45 个在新序列和条件下重新评测时，于原有的 32 步范围内失败。任务固定模块结构，Agent 不自行执行布局布线；后端实现结果应与 Agent 能力分开解读。[完整协议](https://arxiv.org/html/2611.33093v1)介绍评测方法；[作者仓库](https://github.com/frontiereval/AIChipBench)目前提供项目说明与结果素材。
