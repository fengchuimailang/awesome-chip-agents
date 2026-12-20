# TRACE: LLM-Orchestrated Bayesian Optimization for Analog Circuit Sizing

<!-- metadata
{
  "id": "trace-analog-sizing",
  "title": "TRACE: LLM-Orchestrated Bayesian Optimization for Analog Circuit Sizing",
  "name": "TRACE",
  "direction": "analog-rf",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["analog-rf", "sizing", "simulation", "tool-use", "evaluation"],
  "types": ["paper"],
  "links": [
    {"label": "TRACE preprint", "url": "https://arxiv.org/abs/2612.19229", "kind": "paper"},
    {"label": "arXiv DOI registration record", "url": "https://api.datacite.org/dois/10.48550/arXiv.2612.19229", "kind": "source"}
  ],
  "related": ["agenticsizing", "analogagent"],
  "also_in": [],
  "summary": ["Uses an LLM to choose how Bayesian optimization proceeds for analog circuit sizing based on simulation evidence.", "由 LLM 根据仿真证据选择贝叶斯优化的后续操作，用于模拟电路尺寸优化。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Circuit sizing / 电路尺寸优化](../tags/sizing.md) · [Simulation / 仿真](../tags/simulation.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [TRACE preprint](https://arxiv.org/abs/2612.19229)
- **Source / 原始来源：** [arXiv DOI registration record](https://api.datacite.org/dois/10.48550/arXiv.2612.19229)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252307384)
- **DOI：** [10.48550/arxiv.2612.19229](https://doi.org/10.48550/arxiv.2612.19229)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [AgenticSizing](../../resources/analog-rf/agenticsizing.md)
- [AnalogAgent](../../resources/analog-rf/analogagent.md)
<!-- resource:end -->

## English

TRACE lets an LLM use simulation diagnostics, device roles and circuit topology to decide whether to continue Bayesian optimization, refine a local candidate, explore an unsampled region or revise the sizing task. The authors evaluated four circuits in TSMC 28 nm with Cadence Spectre and report the lowest mean simulation count among the compared methods on those circuits.

The preprint was submitted on 11 December 2026 and appeared in the 15 December arXiv announcement.

## 简体中文

TRACE 由 LLM 结合仿真诊断、器件作用与电路拓扑，决定继续贝叶斯优化、局部细化候选方案、探索未采样区域或调整尺寸优化任务。作者使用 Cadence Spectre 评测了四个 TSMC 28 nm 电路，并报告 TRACE 在这些电路上的平均仿真次数低于其他对比方法。

预印本于 2026 年 12 月 11 日提交，并列入 12 月 15 日的 arXiv 公告。
