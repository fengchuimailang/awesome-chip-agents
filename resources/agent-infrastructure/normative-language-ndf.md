# Normative Language: A Practical Specification Format for Complex Systems (NDF)

<!-- metadata
{
  "id": "normative-language-ndf",
  "title": "Normative Language: A Practical Specification Format for Complex Systems (NDF)",
  "name": "Normative Language / NDF",
  "direction": "agent-infrastructure",
  "date": null,
  "date_basis": "unknown",
  "tags": ["specification", "infrastructure", "memory", "overview"],
  "types": ["project", "overview"],
  "links": [
    {"label": "Normative language specification repository (English + Chinese)", "url": "https://github.com/hengliao1972/normative_language", "kind": "repository"},
    {"label": "NDF format specification in Verilax", "url": "https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md", "kind": "source"}
  ],
  "related": ["verilax", "rtlscout", "specloop"],
  "also_in": ["verification-debugging"],
  "summary": [
    "A Markdown-and-Git-based specification format that turns scattered design intent into stable, versioned clauses for humans and agents to build and check against.",
    "基于 Markdown 与 Git 的规范描述格式，把分散的设计意图固化为稳定、可版本化的条款，供人和智能体共同构建与核查。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** Not recorded / 待核实
- **Date basis / 日期依据：** Date not recorded / 日期待核实
- **Type / 类型：** Open-source project / 开源项目; Survey / tutorial / 综述 / 教程
- **Direction / 方向：** Agent Infrastructure and Overviews / Agent 基础设施与综述
- **Tags / 标签：** [Specifications / 规格推断](../tags/specification.md) · [Infrastructure / 基础设施](../tags/infrastructure.md) · [Memory / experience / 记忆与经验](../tags/memory.md) · [Overview / tutorial / 综述 / 教程](../tags/overview.md)

## Links / 相关链接

- **Repository / 仓库：** [Normative language specification repository (English + Chinese)](https://github.com/hengliao1972/normative_language)
- **Source / 原始来源：** [NDF format specification in Verilax](https://github.com/huawei-csl/verilax/blob/main/designs/NDF.md)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [hengliao1972/normative_language](https://github.com/hengliao1972/normative_language) | 32 | 2026-07-28T07:13:10Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |
| [huawei-csl/verilax](https://github.com/huawei-csl/verilax) | 3 | 2026-12-21T13:53:25Z | 2026-12-27T20:28:48Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [Verilax / NDF](../../resources/physical-design/verilax.md)
- [RTLScout](../../resources/rtl-generation/rtlscout.md)
- [SpecLoop](../../resources/verification-debugging/specloop.md)
<!-- resource:end -->

## English

The [Normative Language](https://github.com/hengliao1972/normative_language) repository defines **NDF (Normative Description Format)**, a lightweight way to organize the normative description of a complex system so that both humans and AI agents can build, review and check against it. The specification is published in English and Chinese (Markdown and PDF). It was presented at the 2026 Future Chip Forum by Heng Liao, and is the format adopted by Huawei's [Verilax](https://github.com/huawei-csl/verilax) agentic design flow.

NDF takes a middle path between loose natural-language prose and heavyweight formal methods such as TLA+ or Lean. Natural language remains the primary carrier, but structure is added at the organization layer: the atomic unit is a **clause** with a stable, globally unique ID carrying minimal metadata (kind, level, layer, status, since). Clauses use RFC-2119 keywords (MUST / SHOULD / MAY / MUST NOT) and cross-reference via `[[ID]]`. Three structures coexist — a directory tree for ownership, a graph of semantic relations (`refines`, `depends-on`, `conflicts-with`, `verifies`) for meaning, and Git history for time. A four-level refinement ladder runs from L0 intent to L1 behavioural contract, L2 mechanism and L3 executable model, so completeness becomes a reportable `ndf coverage` figure rather than a feeling.

The format explicitly models imperfection: TBD holes, open questions, known conflicts, and **design options** (parameters that are constants to the RTL implementer but variables to the model developer, with default, explore range and coupling). It treats code as first-class normative content, requires that any human instruction changing design intent terminate as a clause edit or a decision record in the same commit, and imports external standards only as the needed projection with a pointer to the source. A small toolchain (`ndf new-id`, `check`, `trace`, `log`, `diff`, `coverage`, `ingest`, `publish`) operates on plain files without a database. The design goal is that the specification remain a versioned, queryable "bible" of the design at a maintenance cost far below the cost of the design itself.

## 简体中文

[Normative Language](https://github.com/hengliao1972/normative_language) 仓库定义了 **NDF（Normative Description Format，规范描述格式）**：一种组织复杂系统规范性描述的轻量方法，让人和 AI 智能体都能据此构建、审查与核查。规范以中英文（Markdown 与 PDF）发布，由廖恒在 2026 未来芯片论坛上介绍，并已被华为 [Verilax](https://github.com/huawei-csl/verilax) 智能体设计流程采用。

NDF 在松散的自然语言散文与 TLA+、Lean 等重量级形式化方法之间取中间路线：自然语言仍是主要载体，但结构加在组织层。原子单位是带稳定全局唯一 ID 的**条款（clause）**，附带最小元数据（kind、level、layer、status、since）；条款使用 RFC-2119 关键词（MUST / SHOULD / MAY / MUST NOT），通过 `[[ID]]` 交叉引用。三种结构共存：目录树管归属、语义关系图（`refines`、`depends-on`、`conflicts-with`、`verifies`）管意义、Git 历史管时间。四层精化梯从 L0 意图到 L1 行为契约、L2 机制、L3 可执行模型，让规范完整性变成可报告的 `ndf coverage` 数字，而非主观感觉。

该格式显式建模不完美：TBD 空洞、开放问题、已知冲突，以及**设计选项（design option）**——对 RTL 实现者是常量、对模型开发者是变量的参数，带默认值、探索范围与耦合关系。它把代码视为一等规范性内容，要求任何改变设计意图的人类提示都必须在同一提交中沉淀为条款修改或决策记录，对外部标准只导入项目所需的投影并保留来源指针。轻量工具链（`ndf new-id`、`check`、`trace`、`log`、`diff`、`coverage`、`ingest`、`publish`）直接操作普通文件，无需数据库。设计目标是让规范成为版本化、可查询的设计“圣经”，同时维护成本远低于设计本身。
