# CodeV: Empowering LLMs with HDL Generation through Multi-Level Summarization

<!-- metadata
{
  "id": "codev-series",
  "title": "CodeV: Empowering LLMs with HDL Generation through Multi-Level Summarization (with CodeV-R1)",
  "name": "CodeV / CodeV-R1",
  "direction": "rtl-generation",
  "date": "2024-07",
  "date_basis": "arxiv-month",
  "tags": ["rtl", "generation", "evaluation", "tool-use"],
  "types": ["paper", "project"],
  "links": [
    {"label": "CodeV paper (arXiv:2407.10424)", "url": "https://arxiv.org/abs/2407.10424", "kind": "paper"},
    {"label": "CodeV-R1: Reasoning-Enhanced Verilog Generation (arXiv:2505.24183)", "url": "https://arxiv.org/abs/2505.24183", "kind": "paper"},
    {"label": "CodeV series models and datasets on Hugging Face", "url": "https://huggingface.co/collections/zhuyaoyu/codev-series", "kind": "repository"}
  ],
  "related": ["verilogeval", "rtl-repo", "rtlscout"],
  "also_in": [],
  "summary": [
    "Open-source HDL generation models using multi-level summarization and RL with verifiable rewards, covering Verilog and Chisel chat and fill-in-the-middle tasks.",
    "开源 HDL 生成模型系列，采用多层摘要与可验证奖励强化学习，覆盖 Verilog 与 Chisel 的对话和代码补全任务。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2024-07
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Evaluation / 评测](../tags/evaluation.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Paper / 论文：** [CodeV paper (arXiv:2407.10424)](https://arxiv.org/abs/2407.10424)
- **Paper / 论文：** [CodeV-R1: Reasoning-Enhanced Verilog Generation (arXiv:2505.24183)](https://arxiv.org/abs/2505.24183)
- **Repository / 仓库：** [CodeV series models and datasets on Hugging Face](https://huggingface.co/collections/zhuyaoyu/codev-series)

## Paper citations / 论文引用

- **OpenAlex：** Exact DOI not indexed / 未收录该 DOI
- **DOI：** [10.48550/arxiv.2407.10424](https://doi.org/10.48550/arxiv.2407.10424)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [VerilogEval](../../resources/rtl-generation/verilogeval.md)
- [RTL-Repo](../../resources/rtl-generation/rtl-repo.md)
- [RTLScout](../../resources/rtl-generation/rtlscout.md)
<!-- resource:end -->

## English

**CodeV** is a series of open-source HDL generation LLMs from the Institute of Computing Technology, Chinese Academy of Sciences (QiMeng / Chen Yunji team), presented at the 2026 Future Chip Forum. The original [CodeV paper](https://arxiv.org/abs/2407.10424) starts from three observations: real-world HDL code is higher quality than LLM-generated code; models such as GPT-3.5 are better at summarizing HDL than generating it; and an explicit language tag helps adaptation when data is scarce. It therefore builds a fine-tuning pipeline combining multi-level summarization data synthesis with a Chat-FIM-Tag supervised scheme. The resulting CodeV-All model handles both Verilog and Chisel, and both chat and fill-in-the-middle tasks, reaching performance on [VerilogEval](https://arxiv.org/abs/2310.07707) comparable to or better than a Verilog-only tuned model — described by the authors as the first open-source series designed for multi-scenario HDL generation.

[**CodeV-R1**](https://arxiv.org/abs/2505.24183) extends the series with reinforcement learning with verifiable rewards (RLVR) for Verilog generation. It adds a rule-based testbench generator for equivalence checking against golden references, a round-trip data synthesis method that filters inequivalent code–NL pairs, and a two-stage "distill-then-RL" pipeline using an adaptive DAPO algorithm to cut training cost. The authors report CodeV-R1-7B reaching 68.6% pass@1 on VerilogEval v2 and 72.9% on RTLLM v1.1, stating it surpasses the previous best by 12–20% and exceeds DeepSeek-R1-671B on RTLLM; these are paper-reported results. Models, training code and datasets are released on [Hugging Face](https://huggingface.co/collections/zhuyaoyu/codev-series), with the collection reporting over 100k cumulative downloads.

## 简体中文

**CodeV** 是中国科学院计算所（启蒙 / 陈云霁团队）的开源 HDL 生成大模型系列，在 2026 未来芯片论坛上介绍。[CodeV 论文](https://arxiv.org/abs/2407.10424)基于三点观察：真实世界 HDL 代码质量高于模型生成；GPT-3.5 等模型更擅长总结 HDL 而非生成；数据不足时显式语言标签有助于适配目标语言。据此构建了结合多层摘要数据合成与 Chat-FIM-Tag 监督微调的流水线。得到的 CodeV-All 同时支持 Verilog 与 Chisel、对话与代码补全（FIM）任务，在 [VerilogEval](https://arxiv.org/abs/2310.07707) 上达到甚至超过仅用 Verilog 微调的模型，作者称其为首个面向多场景 HDL 生成的开源模型系列。

[**CodeV-R1**](https://arxiv.org/abs/2505.24183) 进一步把可验证奖励强化学习（RLVR）引入 Verilog 生成：用基于规则的测试台生成器对黄金参考做等价检查，用往返数据合成过滤不等价的代码–自然语言对，并采用“先蒸馏再强化”的两阶段流程与自适应 DAPO 算法降低训练成本。作者报告 CodeV-R1-7B 在 VerilogEval v2 上 pass@1 达 68.6%、在 RTLLM v1.1 上达 72.9%，超过此前最好水平 12–20%，并在 RTLLM 上超过 DeepSeek-R1-671B；这些为论文自报结果。模型、训练代码与数据集已在 [Hugging Face](https://huggingface.co/collections/zhuyaoyu/codev-series) 开源，合集累计下载量超过 10 万。
