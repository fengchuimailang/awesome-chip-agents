# TedBrain 模拟电路打榜平台 · OpenPDK 工艺库与 PDK 开发 SDK

<!-- metadata
{
  "id": "tedbrain",
  "title": "TedBrain 模拟电路打榜平台 · OpenPDK 工艺库与 PDK 开发 SDK",
  "name": "TedBrain / OpenPDK",
  "direction": "analog-rf",
  "date": "2026-12-17",
  "date_basis": "source",
  "tags": ["analog-rf", "benchmark", "evaluation", "infrastructure", "vendor-report"],
  "types": ["platform", "project"],
  "links": [
    {"label": "TedBrain analog leaderboard platform", "url": "https://tedbrain.com/", "kind": "source"},
    {"label": "OpenPDK SDK and synthetic PDKs (MIT)", "url": "https://github.com/ted-team/openpdk", "kind": "repository"}
  ],
  "related": ["amschem", "razavi-bench"],
  "also_in": [],
  "summary": [
    "Analog circuit leaderboard platform announced with the MIT-licensed OpenPDK SDK shipping synthetic PDKs, QA suites and an agent development skill.",
    "模拟电路打榜平台，随附 MIT 协议的 OpenPDK SDK，提供合成 PDK、随库 QA 与 Agent 开发技能。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md) · [Benchmarks](../benchmarks/README.md) · [基准与数据集](../benchmarks/README_zh.md)

- **Date / 日期：** 2026-12-17
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Tool / platform / 工具 / 平台; Open-source project / 开源项目
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Benchmark / 基准](../tags/benchmark.md) · [Evaluation / 评测](../tags/evaluation.md) · [Infrastructure / 基础设施](../tags/infrastructure.md) · [Vendor-reported / 厂商报告](../tags/vendor-report.md)

## Links / 相关链接

- **Source / 原始来源：** [TedBrain analog leaderboard platform](https://tedbrain.com/)
- **Repository / 仓库：** [OpenPDK SDK and synthetic PDKs (MIT)](https://github.com/ted-team/openpdk)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [ted-team/openpdk](https://github.com/ted-team/openpdk) | 13 | 2026-12-25T08:02:57Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [AMSchem](../../resources/analog-rf/amschem.md)
- [Razavi-Bench](../../resources/analog-rf/razavi-bench.md)
<!-- resource:end -->

## English

[TedBrain](https://tedbrain.com/) presents itself as an analog circuit leaderboard platform ("模拟电路打榜平台 — 多赛道竞技大厅") with multiple competition tracks. The platform team describes tracks such as operational-amplifier design with an open evaluation mechanism, and an MCP service (tedbrain-mcp) that lets AI assistants call EDA tools for front-end-to-layout agentic design. These platform details are team-reported: the site is JavaScript-rendered and its track content could not be independently verified at collection time, and no public repository for the platform or tedbrain-mcp is recorded.

The verified open component is [OpenPDK](https://github.com/ted-team/openpdk) (MIT, repository created 17 December 2026): a toolchain for building, validating and delivering synthetic planar CMOS PDKs, plus a bundled PDK collection. The SDK (Python 3.9+ standard library) generates technology files, DRF, PCells, schematic symbols, stop views, Spectre models, Calibre SVRF, TED TPDK products, QA and manuals from ordered JSON requests, with offline consistency checks and real-tool Virtuoso/TED/Spectre/Calibre/vlink acceptance gates. It ships the `mini` teaching PDK (0.18 µm, 1.2 V) and six synthetic nodes (mock180/130/90/65/40/28), each delivered in both Cadence OA and TED TPDK forms with BSIM4 4.8.1 Spectre models, Calibre DRC/LVS/xRC rules and per-PDK QA (482 checks for mini, 481 for mock nodes). Two end-to-end circuit benchmarks are included: a five-stage inverter ring oscillator and a five-transistor single-stage OTA with DRC/LVS/PEX and pre/post-layout simulation. These are synthetic, predictive PDKs for education, research and agent evaluation, not manufacturable foundry nodes. The repository also ships an `openpdk-dev` agent skill for adding or modifying devices, PCells, rules and model corners and running DRC/LVS/PEX/simulation regressions, making it explicitly agent-usable infrastructure for analog design evaluation.

## 简体中文

[TedBrain](https://tedbrain.com/) 自述为「模拟电路打榜平台 — 多赛道竞技大厅」，设多个竞赛赛道。平台团队描述了运放设计等赛题与向选手开放的评测机制，以及让 AI 助手调用 EDA 工具、实现前端到版图智能体化设计的 MCP 服务（tedbrain-mcp）。这些平台细节属团队报告：站点为 JavaScript 渲染，采集时未能独立核实赛道内容，平台与 tedbrain-mcp 的公开仓库暂未记录。

已核实的开放组件是 [OpenPDK](https://github.com/ted-team/openpdk)（MIT 协议，仓库创建于 2026 年 12 月 17 日）：用于构建、验证与交付合成平面 CMOS PDK 的工具链及配套工艺库集合。SDK（Python 3.9+ 标准库）以有序 JSON 请求驱动生成技术文件、DRF、PCell、原理图符号、停止视图、Spectre 模型、Calibre SVRF、TED TPDK 产物、随库 QA 与手册，并提供离线一致性检查与 Virtuoso/TED/Spectre/Calibre/vlink 实机验收门禁。内置 `mini` 教学 PDK（0.18 µm、1.2 V）与六套合成节点（mock180/130/90/65/40/28），每套同时交付 Cadence OA 与 TED TPDK 两种形态，含 BSIM4 4.8.1 Spectre 模型、Calibre DRC/LVS/xRC 规则及随库 QA（mini 482 项、mock 481 项）。附带两套端到端电路基准：五级反相器环振与五管单级 OTA，覆盖 DRC/LVS/PEX 与前后仿。这些是面向教学、研究与 Agent 评测的合成预测 PDK，并非可流片的代工厂节点。仓库还提供 `openpdk-dev` Agent 技能，指导增改器件、PCell、规则与模型角并执行 DRC/LVS/PEX/仿真回归，是显式面向智能体的模拟设计评测基础设施。
