# Triptych: Benchmarking LLM Agents on RTL Bugs with Linked Root Causes, Assertions, and Stimuli

<!-- metadata
{
  "id": "triptych",
  "title": "Triptych: Benchmarking LLM Agents on RTL Bugs with Linked Root Causes, Assertions, and Stimuli",
  "name": "Triptych",
  "direction": "verification-debugging",
  "date": "2026-12-16",
  "date_basis": "source",
  "tags": [
    "rtl",
    "debugging",
    "verification",
    "testbench",
    "benchmark",
    "evaluation",
    "repository-level"
  ],
  "types": [
    "paper",
    "benchmark"
  ],
  "links": [
    {
      "label": "Triptych paper",
      "url": "https://arxiv.org/abs/2612.26821",
      "kind": "paper"
    }
  ],
  "related": ["veribugbench", "chiprogrambench", "hwre-bench"],
  "also_in": [],
  "summary": [
    "Benchmarks repository-level RTL agents on linked bug localization, assertion generation and bug-triggering stimulus tasks across 130 bugs in six processor and SoC designs.",
    "在六个处理器与 SoC 设计的 130 个缺陷上，通过相互关联的缺陷定位、断言生成和缺陷触发激励任务评测仓库级 RTL Agent。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-16
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Debugging / 调试](../tags/debugging.md) · [Verification / 验证](../tags/verification.md) · [Testbench / 测试平台](../tags/testbench.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md) · [Repository-level tasks / 仓库级任务](../tags/repository-level.md)

## Links / 相关链接

- **Paper / 论文：** [Triptych paper](https://arxiv.org/abs/2612.26821)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252668172)
- **DOI：** [10.48550/arxiv.2612.26821](https://doi.org/10.48550/arxiv.2612.26821)
- **Fetched (UTC) / 采集时间：** 2026-12-21T04:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [VeriBugBench](../../resources/verification-debugging/veribugbench.md)
- [ChiProgramBench](../../resources/verification-debugging/chiprogrambench.md)
- [HWRE-Bench](../../resources/verification-debugging/hwre-bench.md)
<!-- resource:end -->

## English

Triptych annotates 130 RTL bugs across six processor and SoC repositories with linked root-cause statements, violation-detecting assertions, and positive or negative stimuli. Co-simulation validates the references, while separate tasks score module and statement localization, assertion generation, and bug-triggering stimulus generation. The benchmark contains 1,300 task instances over 122,888 lines of RTL. In the paper's evaluation of seven agents, average F1 was 83.0% for module localization, 54.0% for statement localization, 61.4% for assertion generation, and 46.5% for stimulus generation. The paper was first submitted to arXiv on 16 December 2026.

## 简体中文

Triptych 在六个处理器与 SoC 仓库的 130 个 RTL 缺陷上，关联缺陷根因语句、检测违规的断言以及正负激励。论文通过协同仿真验证这些参考内容，并分别评测模块定位、语句定位、断言生成和触发缺陷的激励生成，共包含 1,300 个任务实例和 122,888 行 RTL。在七个 Agent 的评测中，模块定位平均 F1 为 83.0%，语句定位为 54.0%，断言生成为 61.4%，激励生成为 46.5%。论文于 2026 年 12 月 16 日首次提交 arXiv。
