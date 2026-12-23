# RTLuminate: Illuminating RTL Code Generation with Assertion Feedback

<!-- metadata
{
  "id": "rtluminate",
  "title": "RTLuminate: Illuminating RTL Code Generation with Assertion Feedback",
  "name": "RTLuminate",
  "direction": "rtl-generation",
  "date": "2026-11-30",
  "date_basis": "source",
  "tags": ["rtl", "generation", "verification", "simulation", "debugging"],
  "types": ["paper"],
  "links": [
    {
      "label": "RTLuminate: Illuminating RTL Code Generation with Assertion Feedback",
      "url": "https://arxiv.org/abs/2611.41490",
      "kind": "paper"
    }
  ],
  "related": ["verilogeval", "rtllm"],
  "also_in": ["verification-debugging"],
  "summary": [
    "Uses mined assertions and an open-source small language model to interpret failures and iteratively refine generated RTL.",
    "利用挖掘的断言和开源小语言模型解释失败，并迭代修正生成的 RTL。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11-30
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Verification / 验证](../tags/verification.md) · [Simulation / 仿真](../tags/simulation.md) · [Debugging / 调试](../tags/debugging.md)

## Links / 相关链接

- **Paper / 论文：** [RTLuminate: Illuminating RTL Code Generation with Assertion Feedback](https://arxiv.org/abs/2611.41490)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241982456)
- **DOI：** [10.48550/arxiv.2611.41490](https://doi.org/10.48550/arxiv.2611.41490)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [VerilogEval](../../resources/rtl-generation/verilogeval.md)
- [RTLLM](../../resources/rtl-generation/rtllm.md)
<!-- resource:end -->

## English

[RTLuminate: Illuminating RTL Code Generation with Assertion Feedback](https://arxiv.org/abs/2611.41490) (2026-11-30) presents a reference-assisted workflow for open-source small language models. It mines behavioral assertions from trusted reference simulation traces, uses the same model to interpret assertion failures, and feeds actionable summaries back into iterative RTL refinement without fine-tuning. The preprint evaluates 1.3B–14B models on VerilogEval-Human v2 and RTLLM v2.1, reporting pass-rate gains of up to 34.6 and 22.0 percentage points respectively; these results are reported by the paper and have not been independently reproduced here.

## 简体中文

[RTLuminate: Illuminating RTL Code Generation with Assertion Feedback](https://arxiv.org/abs/2611.41490)（2026-11-30）提出面向开源小语言模型的参考辅助流程：从可信参考仿真轨迹中挖掘行为断言，让同一模型解释断言失败，并将可执行的反馈用于迭代修正 RTL，无需微调。预印本在 VerilogEval-Human v2 和 RTLLM v2.1 上评测 1.3B–14B 模型，报告的通过率最高分别提升 34.6 和 22.0 个百分点；以上结果来自论文，本仓库未独立复现。
