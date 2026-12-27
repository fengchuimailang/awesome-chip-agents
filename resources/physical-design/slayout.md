# SGLayout: Schema-Guided Closed-Loop Refinement for LLM-Driven Parameterized Layout Generation

<!-- metadata
{
  "id": "slayout",
  "title": "SGLayout: Schema-Guided Closed-Loop Refinement for LLM-Driven Parameterized Layout Generation",
  "name": "SGLayout",
  "direction": "physical-design",
  "date": "2026-11",
  "date_basis": "arxiv-month",
  "tags": ["physical-design", "generation", "drc", "evaluation", "benchmark"],
  "types": ["paper", "project"],
  "links": [
    {"label": "SGLayout paper (arXiv:2611.25410, ICCAD 2026)", "url": "https://arxiv.org/abs/2611.25410", "kind": "paper"},
    {"label": "SGLayout 112-task benchmark", "url": "https://github.com/Zeplll/SGLayout-benchmark", "kind": "repository"}
  ],
  "related": ["goalevolve", "trace-analog-sizing", "chateda", "ams-layoutbench"],
  "also_in": ["analog-rf"],
  "summary": [
    "Schema-guided self-refining framework that maps geometric DRC and intent findings back to precise code targets in LLM-generated parameterized layouts.",
    "模式引导的自精化框架，把几何域 DRC 与设计意图反馈精确映射回代码目标，用于 LLM 生成的参数化版图。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-11
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Physical Design and EDA Flows / 物理设计与 EDA 流程
- **Tags / 标签：** [Physical design / 物理设计](../tags/physical-design.md) · [Code generation / 代码生成](../tags/generation.md) · [DRC / DRC](../tags/drc.md) · [Evaluation / 评测](../tags/evaluation.md) · [Benchmark / 基准](../tags/benchmark.md)

## Links / 相关链接

- **Paper / 论文：** [SGLayout paper (arXiv:2611.25410, ICCAD 2026)](https://arxiv.org/abs/2611.25410)
- **Repository / 仓库：** [SGLayout 112-task benchmark](https://github.com/Zeplll/SGLayout-benchmark)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7237044538)
- **DOI：** [10.48550/arxiv.2611.25410](https://doi.org/10.48550/arxiv.2611.25410)
- **Fetched (UTC) / 采集时间：** 2026-12-27T20:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [Zeplll/SGLayout-benchmark](https://github.com/Zeplll/SGLayout-benchmark) | 0 | 2026-06-15T10:05:28Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [GoalEvolve](../../resources/physical-design/goalevolve.md)
- [TRACE](../../resources/analog-rf/trace-analog-sizing.md)
- [ChatEDA](../../resources/physical-design/chateda.md)
- [AMS-LayoutBench](../../resources/analog-rf/ams-layoutbench.md)
<!-- resource:end -->

## English

[SGLayout](https://arxiv.org/abs/2611.25410) (ICCAD 2026, CUHK Bei Yu team) addresses a core gap in LLM-driven parameterized layout generation: layout is produced in code space (through programmatic environments such as GDSFactory) but correctness is judged in geometry space, so raw DRC feedback rarely reveals which code snippet or parameter is at fault, trapping refinement in blind refactoring. SGLayout inserts an **execution-derived schema** between the two spaces. After each generated layout program runs, the system extracts a structured schema recording the correspondence between code-level instances and their geometric attributes, creating a bidirectional link between code and geometry.

The framework evaluates layouts on two complementary dimensions — intent compliance (quantitative structural checking plus qualitative vision-language assessment) and rule compliance (DRC) — then back-projects every finding through the schema onto precise code targets for surgical repair, iterating until convergence. The authors release a benchmark of 112 GDSFactory tasks spanning photonic, analog and mixed-signal layouts, each with an executable evaluation protocol combining structural intent checkers, a VLM visual gate and DRC review. The [benchmark repository](https://github.com/Zeplll/SGLayout-benchmark) also ships evaluator-reliability suites. The paper reports a 76.79% pass rate versus 50.89% for the strongest baseline; this is a paper-reported result.

## 简体中文

[SGLayout](https://arxiv.org/abs/2611.25410)（ICCAD 2026，香港中文大学余备团队）针对 LLM 驱动参数化版图生成的核心缺口：版图在代码空间（通过 GDSFactory 等编程环境）生成，但正确性在几何域判定，原始 DRC 反馈往往无法指出是哪段代码或哪个参数出错，使迭代陷入盲目重构。SGLayout 在两个空间之间插入**执行导出的模式（schema）**：每次生成的版图程序执行后，系统抽取结构化模式，记录代码级实例与其几何属性的对应关系，建立代码与几何之间的双向链接。

框架从两个互补维度评估版图——意图合规（定量结构检查 + 定性视觉语言评估）与规则合规（DRC）——再通过模式把每条发现反向投影到精确的代码目标做定点修复，迭代至收敛。作者发布了 112 个 GDSFactory 任务的基准，覆盖光子、模拟与混合信号版图，每个任务配可执行评测协议（结构意图检查器 + VLM 视觉门 + DRC 复核），[基准仓库](https://github.com/Zeplll/SGLayout-benchmark)还附带评测器可靠性测试集。论文报告通过率 76.79%，最强基线为 50.89%；此为论文自报结果。
