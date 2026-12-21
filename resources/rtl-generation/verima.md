# VeriMA: Memory-Enhanced LLM Agents for Verilog Code Generation

<!-- metadata
{
  "id": "verima",
  "title": "VeriMA: Memory-Enhanced LLM Agents for Verilog Code Generation",
  "name": "VeriMA",
  "direction": "rtl-generation",
  "date": "2026-12-15",
  "date_basis": "source",
  "tags": ["rtl", "generation", "multi-agent", "waveform", "memory"],
  "types": ["paper", "project"],
  "links": [
    {"label": "VeriMA paper", "url": "https://arxiv.org/abs/2612.23601", "kind": "paper"},
    {"label": "VeriMA toolkit, prompts and evaluation interfaces", "url": "https://github.com/yuxinzhao439-afk/verima-toolkit", "kind": "repository"}
  ],
  "related": ["mage", "verilogcoder", "verilogeval", "rtllm"],
  "also_in": ["verification-debugging"],
  "summary": ["Coordinates RTL generation and waveform-guided repair with structured debugging evidence and loop-local, task-local and cross-task memory.", "结合结构化调试证据及循环内、任务内和跨任务记忆，协调 RTL 生成与波形引导的修复。"]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-15
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** RTL Generation and Editing / RTL 生成与编辑
- **Tags / 标签：** [RTL / RTL](../tags/rtl.md) · [Code generation / 代码生成](../tags/generation.md) · [Multi-agent / 多 Agent](../tags/multi-agent.md) · [Waveforms / 波形分析](../tags/waveform.md) · [Memory / experience / 记忆与经验](../tags/memory.md)

## Links / 相关链接

- **Paper / 论文：** [VeriMA paper](https://arxiv.org/abs/2612.23601)
- **Repository / 仓库：** [VeriMA toolkit, prompts and evaluation interfaces](https://github.com/yuxinzhao439-afk/verima-toolkit)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7252495958)
- **DOI：** [10.48550/arxiv.2612.23601](https://doi.org/10.48550/arxiv.2612.23601)
- **Fetched (UTC) / 采集时间：** 2026-12-20T19:53:23Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [yuxinzhao439-afk/verima-toolkit](https://github.com/yuxinzhao439-afk/verima-toolkit) | 1 | 2026-12-13T11:11:38Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [MAGE](../../resources/rtl-generation/mage.md)
- [VerilogCoder](../../resources/rtl-generation/verilogcoder.md)
- [VerilogEval](../../resources/rtl-generation/verilogeval.md)
- [RTLLM](../../resources/rtl-generation/rtllm.md)
<!-- resource:end -->

## English

VeriMA routes retrieved RTL candidates, design knowledge, simulation results and previous attempts through a multi-agent generation workflow. A diagnosis agent interprets waveform mismatches into repair evidence, and a repair agent edits the RTL. Memory retains active debugging hypotheses, task-specific reflections and reusable insights from successful designs.

The authors report functional pass rates of 97.4% on VerilogEval v2 and 88.0% on RTLLM v2, with additional toolkit evaluation on RealBench. The public toolkit includes prompts, benchmark loaders and evaluation interfaces. The preprint was submitted on 15 December 2026 and appeared in the 16 December arXiv announcement.

## 简体中文

VeriMA 在多 Agent 生成流程中调度检索到的 RTL 候选、电路设计知识、仿真结果和历史尝试。诊断 Agent 将波形不匹配转化为修复依据，修复 Agent 据此修改 RTL。记忆模块分别保留当前调试假设、任务内反思和从成功设计中提炼的可复用经验。

作者报告，在 VerilogEval v2 和 RTLLM v2 上的功能通过率分别为 97.4% 和 88.0%，并使用 RealBench 进一步评测工具包。公开工具包提供提示词、基准加载器和评测接口。预印本于 2026 年 12 月 15 日提交，并列入 12 月 16 日的 arXiv 公告。
