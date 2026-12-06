# SecRTL-Bench: Benchmarking LLMs on IP-Level RTL Vulnerability Detection, Localization, and Repair

<!-- metadata
{
  "id": "secrtl-bench",
  "title": "SecRTL-Bench: Benchmarking LLMs on IP-Level RTL Vulnerability Detection, Localization, and Repair",
  "name": "SecRTL-Bench",
  "direction": "verification-debugging",
  "date": "2026-11-26",
  "date_basis": "source",
  "tags": ["rtl", "verification", "benchmark", "evaluation", "multi-agent"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "SecRTL-Bench paper", "url": "https://arxiv.org/abs/2611.35437", "kind": "paper"},
    {"label": "SecRTL-Bench evaluation and data-generation code", "url": "https://github.com/QianPeng369/SecRTL-Bench", "kind": "repository"}
  ],
  "related": ["veribugbench", "hwe-bench-bug-repair"],
  "also_in": ["rtl-generation"],
  "summary": [
    "Benchmarks LLM detection, localization, and repair of security vulnerabilities in real IP-level RTL, with verification-backed vulnerability evidence.",
    "评测 LLM 对真实 IP 级 RTL 安全漏洞的检测、定位和修复，并提供经验证的漏洞证据。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-11-26
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Verification / 验证](../tags/verification.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md) · [Multi-agent / 多 Agent](../tags/multi-agent.md)

## Links / 相关链接

- **Paper / 论文：** [SecRTL-Bench paper](https://arxiv.org/abs/2611.35437)
- **Repository / 仓库：** [SecRTL-Bench evaluation and data-generation code](https://github.com/QianPeng369/SecRTL-Bench)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7241592910)
- **DOI：** [10.48550/arxiv.2611.35437](https://doi.org/10.48550/arxiv.2611.35437)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [QianPeng369/SecRTL-Bench](https://github.com/QianPeng369/SecRTL-Bench) | 1 | 2026-11-30T02:43:19Z | 2026-12-06T22:42:05Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [VeriBugBench](../../resources/verification-debugging/veribugbench.md)
- [HWE-Bench · Bug repair](../../resources/verification-debugging/hwe-bench-bug-repair.md)
<!-- resource:end -->

## English

[SecRTL-Bench](https://arxiv.org/abs/2611.35437) evaluates LLMs on hardware vulnerability detection, localization, and repair in IP-level RTL. Its multi-agent data-generation pipeline creates clean, vulnerable, and repaired variants, with calibrated verification environments and evidence for the injected security violations. The paper describes 413 vulnerability instances spanning 31 hardware CWE weaknesses and scores detection, line-level localization, and functionally and security-correct repair.

The [public repository](https://github.com/QianPeng369/SecRTL-Bench) includes the evaluation harness, generation pipeline, and hardware CWE catalog. The benchmark packages and RTL corpus are distributed separately through links in the repository README. The preprint reports the benchmark results; they have not been independently reproduced here.

## 简体中文

[SecRTL-Bench](https://arxiv.org/abs/2611.35437) 评测 LLM 对 IP 级 RTL 硬件漏洞的检测、定位和修复能力。其多 Agent 数据生成流程构造干净、含漏洞和修复后的设计版本，并使用校准后的验证环境为注入的安全漏洞提供证据。论文介绍了涵盖 31 类硬件 CWE 的 413 个漏洞实例，并综合评估漏洞检测、行级定位，以及功能和安全属性均正确的修复。

[公开仓库](https://github.com/QianPeng369/SecRTL-Bench)包含评测框架、数据生成流程和硬件 CWE 分类。基准包和 RTL 语料通过仓库 README 中的链接另行分发。评测结果来自预印本，本仓库未独立复现。
