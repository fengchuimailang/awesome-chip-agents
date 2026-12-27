# BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout

<!-- metadata
{
  "id": "beyonddrc",
  "title": "BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout",
  "name": "BeyondDRC",
  "direction": "analog-rf",
  "date": "2026-12-21",
  "date_basis": "source",
  "tags": ["analog-rf", "physical-design", "drc", "benchmark", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "BeyondDRC paper", "url": "https://arxiv.org/abs/2612.35410", "kind": "paper"},
    {"label": "BeyondDRC tasks, human reference layouts and verifier", "url": "https://github.com/LiixTT/BeyondDRC", "kind": "repository"},
    {"label": "BeyondDRC project page", "url": "https://liixtt.github.io/BeyondDRC/", "kind": "source"}
  ],
  "related": ["ams-layoutbench"],
  "also_in": ["physical-design"],
  "summary": ["Evaluates LLM-agent layouts for 30 SKY130A analog circuits against human references using basic verification and five held-out physical stress tests.", "以人工参考版图为参照，通过基础验证与五类隐藏物理压力测试，评测 LLM Agent 为 30 个 SKY130A 模拟电路生成的版图。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-21
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Physical design / 物理设计](../tags/physical-design.md) · [DRC / DRC](../tags/drc.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [BeyondDRC paper](https://arxiv.org/abs/2612.35410)
- **Repository / 仓库：** [BeyondDRC tasks, human reference layouts and verifier](https://github.com/LiixTT/BeyondDRC)
- **Source / 原始来源：** [BeyondDRC project page](https://liixtt.github.io/BeyondDRC/)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7253993943)
- **DOI：** [10.48550/arxiv.2612.35410](https://doi.org/10.48550/arxiv.2612.35410)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [LiixTT/BeyondDRC](https://github.com/LiixTT/BeyondDRC) | 52 | 2026-12-25T15:14:41Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [AMS-LayoutBench](../../resources/analog-rf/ams-layoutbench.md)
<!-- resource:end -->

## English

BeyondDRC evaluates analog IC layout agents on 30 SKY130A circuits, with human-expert reference layouts produced over 248 hours. Layouts undergo basic verification followed by five deterministic, first-order physical stress tests covering via redundancy, electromigration, resistive substrate coupling, process gradients and well proximity effects. The preprint was submitted on 21 December 2026. Across 270 runs by nine agents, the authors report that 94.5% of layouts passing basic verification trail human experts on at least one stress test. The repository provides task packages, human reference layouts, verifier tooling and reproduction instructions. [Paper](https://arxiv.org/abs/2612.35410) · [Official repository](https://github.com/LiixTT/BeyondDRC)

## 简体中文

BeyondDRC 在 30 个 SKY130A 电路上评测模拟 IC 版图 Agent，并提供耗时 248 小时完成的人工专家参考版图。版图经过基础验证后，接受过孔冗余、电迁移、电阻性衬底耦合、工艺梯度与阱邻近效应五类确定性一阶物理压力测试。预印本于 2026 年 12 月 21 日提交。作者报告，在九个 Agent 的 270 次运行中，通过基础验证的版图有 94.5% 在至少一项压力测试上落后于人工专家。仓库提供任务包、人工参考版图、验证工具及复现说明。[论文](https://arxiv.org/abs/2612.35410) · [官方仓库](https://github.com/LiixTT/BeyondDRC)
