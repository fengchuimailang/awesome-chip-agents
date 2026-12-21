# DeepPCB: Can AI Models Function as Practical PCB Co-Designers?

<!-- metadata
{
  "id": "deeppcb",
  "title": "DeepPCB: Can AI Models Function as Practical PCB Co-Designers?",
  "name": "DeepPCB",
  "direction": "board-system-design",
  "date": "2026-12-14",
  "date_basis": "source",
  "tags": ["board", "benchmark", "dataset", "drc", "evaluation"],
  "types": ["paper", "benchmark"],
  "links": [
    {"label": "DeepPCB paper", "url": "https://arxiv.org/abs/2612.22897", "kind": "paper"},
    {"label": "Tasks, evaluation tools and archived runs", "url": "https://github.com/arx-lab/deeppcb", "kind": "repository"},
    {"label": "Public artifact archive", "url": "https://github.com/arx-lab/deeppcb/commit/4489bbd3ae925bda374c02a5e19599a1fd5b5e87", "kind": "source"}
  ],
  "related": ["som-c1-pcb-routing-benchmark", "hwe-bench-schematic"],
  "also_in": [],
  "summary": ["Evaluates AI agents on 14 KiCad placement and routing tasks using connectivity, design-rule checks and engineering criteria.", "用连通性、设计规则检查和工程准则评测 AI Agent 完成 14 项 KiCad 布局布线任务的能力。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-14
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Benchmark / dataset / 基准 / 数据集
- **Direction / 方向：** Board, Packaging and System Design / 板级、封装与系统设计
- **Tags / 标签：** [Board / PCB / 板级 / PCB](../tags/board.md) · [Benchmark / 基准](../tags/benchmark.md) · [Dataset / 数据集](../tags/dataset.md) · [DRC / DRC](../tags/drc.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [DeepPCB paper](https://arxiv.org/abs/2612.22897)
- **Repository / 仓库：** [Tasks, evaluation tools and archived runs](https://github.com/arx-lab/deeppcb)
- **Source / 原始来源：** [Public artifact archive](https://github.com/arx-lab/deeppcb/commit/4489bbd3ae925bda374c02a5e19599a1fd5b5e87)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252495158)
- **DOI：** [10.48550/arxiv.2612.22897](https://doi.org/10.48550/arxiv.2612.22897)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [arx-lab/deeppcb](https://github.com/arx-lab/deeppcb) | 3 | 2026-12-14T18:31:30Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [SOM-C1 PCB Routing Benchmark](../../resources/board-system-design/som-c1-pcb-routing-benchmark.md)
- [HWE-Bench · Schematic design](../../resources/board-system-design/hwe-bench-schematic.md)
<!-- resource:end -->

## English

DeepPCB draws 14 placement and routing tasks from 11 open-source hardware designs. Each task provides a starting KiCad project and an engineering brief. The authors report that 652 of 672 submitted layouts were fully connected and passed KiCad DRC, while 206 met every applicable engineering criterion. The review combines programmatic measurements with an AI reviewer applying criteria defined by electrical engineers.

The authors archived the tasks, KiCad environment and run results on 14 December 2026 UTC. The preprint was submitted that day and appeared in the 15 December arXiv announcement.

## 简体中文

DeepPCB 从 11 个开源硬件设计中整理了 14 项布局布线任务。每项任务提供 KiCad 起始工程和工程要求。作者报告，672 份布局中有 652 份完成全部连线并通过 KiCad DRC，有 206 份满足所有适用的工程准则。评审结合程序化测量和 AI 审查，后者依据电气工程师制定的准则评分。

作者于 2026 年 12 月 14 日（UTC）公开归档任务、KiCad 环境和运行结果。预印本同日提交，并列入 12 月 15 日的 arXiv 公告。
