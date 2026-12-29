# RTLSleuth

<!-- metadata
{
  "id": "rtlsleuth",
  "title": "RTLSleuth",
  "name": "RTLSleuth",
  "direction": "verification-debugging",
  "date": "2026-12-27",
  "date_basis": "source",
  "tags": ["rtl", "debugging", "simulation", "waveform", "tool-use"],
  "types": ["project"],
  "links": [
    {"label": "RTLSleuth implementation, debugging tools and evaluation records", "url": "https://github.com/MengArthur/RTLSleuth", "kind": "repository"},
    {"label": "Initial release commit dated 27 December 2026", "url": "https://github.com/MengArthur/RTLSleuth/commit/48c067cf2503d9835750491cbab38cc4b139c746", "kind": "source"}
  ],
  "related": [],
  "also_in": [],
  "summary": [
    "An RTL debugging prototype combining failing-test reduction, netlist and waveform tracing, and an LLM repair loop, with author-reported evaluations on injected CPU bugs and additional designs.",
    "结合失败测试缩减、网表与波形追踪及 LLM 修复循环的 RTL 调试原型，提供作者在 CPU 注入错误及其他设计上的评测记录。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-27
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Open-source project / 开源项目
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Debugging / 调试](../tags/debugging.md) · [Simulation / 仿真](../tags/simulation.md) · [Waveforms / 波形分析](../tags/waveform.md) · [Tool use / 工具调用](../tags/tool-use.md)

## Links / 相关链接

- **Repository / 仓库：** [RTLSleuth implementation, debugging tools and evaluation records](https://github.com/MengArthur/RTLSleuth)
- **Source / 原始来源：** [Initial release commit dated 27 December 2026](https://github.com/MengArthur/RTLSleuth/commit/48c067cf2503d9835750491cbab38cc4b139c746)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [MengArthur/RTLSleuth](https://github.com/MengArthur/RTLSleuth) | — | — | — | Unavailable / 暂不可用 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。
<!-- resource:end -->

## English

RTLSleuth reduces failing tests and traces incorrect values through a netlist and simulation waveforms to guide an LLM's RTL edits. The repository provides MCP tools, a debugging skill, command-line and browser interfaces, tests, and evaluation records. The recorded date follows the initial release commit dated 27 December 2026.

The author reports 80 of 86 sessions repairing all four injected bugs in PicoRV32 variants, compared with 69 of 86 for the same agent with source access and test feedback. Mean reported model cost falls from about USD 0.105 to USD 0.029 per session. Grading uses hidden tests and equivalence checks, with additional tests when equivalence is not proven. The later 19-variant check yields 37 of 38 repairs versus 35 of 38, with a repair-rate difference interval that includes zero. Cost savings have stronger support than repair-rate generalization in that check. The project also reports GPU and NPU experiments. Results are author-reported and have not been independently reproduced for this catalog. The main comparison reuses one CPU design with injected bugs. Icarus Verilog and single-main-clock tracing limit supported designs, and industrial-scale applicability remains unverified. [Implementation and experiment notes](https://github.com/MengArthur/RTLSleuth) · [Later evaluation](https://github.com/MengArthur/RTLSleuth/blob/main/results/clean_check.md)

## 简体中文

RTLSleuth 缩减失败测试，并结合网表与仿真波形反向追踪错误值，为 LLM 修改 RTL 提供依据。仓库提供 MCP 工具、调试技能、命令行与浏览器界面、测试及评测记录。记录日期沿用标注为 2026 年 12 月 27 日的首次发布提交。

作者报告，在每个变体注入四处错误的 PicoRV32 实验中，86 次会话有 80 次完成全部修复，同一 Agent 仅使用源码访问与测试反馈时为 69 次。报告的平均模型费用由每次约 0.105 美元降至 0.029 美元。评分使用隐藏测试与等价检查，未能证明等价时追加测试。后续 19 个变体的检查结果为 38 次会话修复 37 次，基线为 35 次，修复率差异区间包含零；该检查对成本节省的支持强于对修复率泛化的支持。项目另报告 GPU 与 NPU 实验。以上均为作者报告，本目录未独立复现。主要对比重复使用同一个 CPU 设计的注入错误，Icarus Verilog 与单主时钟追踪限制了可支持的设计，工业规模适用性尚未验证。[实现与实验说明](https://github.com/MengArthur/RTLSleuth) · [后续评测](https://github.com/MengArthur/RTLSleuth/blob/main/results/clean_check.md)
