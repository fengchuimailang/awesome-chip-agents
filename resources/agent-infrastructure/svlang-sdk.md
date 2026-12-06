# svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Frontend Verification and EDA

<!-- metadata
{
  "id": "svlang-sdk",
  "title": "svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Frontend Verification and EDA",
  "name": "svlang-sdk",
  "direction": "agent-infrastructure",
  "date": "2026-12-02",
  "date_basis": "source",
  "tags": ["infrastructure", "tool-use", "rtl", "verification"],
  "types": ["paper"],
  "links": [
    {
      "label": "svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Frontend Verification and EDA",
      "url": "https://arxiv.org/abs/2612.03431",
      "kind": "paper"
    }
  ],
  "related": [],
  "also_in": ["verification-debugging"],
  "summary": [
    "Describes a shared incremental hardware compiler SDK with MCP tools for agent access to design hierarchy, connectivity, lint and transactional edits.",
    "介绍共享的增量硬件编译器 SDK，通过 MCP 工具支持 Agent 查询设计层次、连接关系和 lint 结果，并执行事务式编辑。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-02
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Agent Infrastructure and Overviews / Agent 基础设施与综述
- **Tags / 标签：** [Infrastructure / 基础设施](../tags/infrastructure.md) · [Tool use / 工具调用](../tags/tool-use.md) · [RTL / RTL](../tags/rtl.md) · [Verification / 验证](../tags/verification.md)

## Links / 相关链接

- **Paper / 论文：** [svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Frontend Verification and EDA](https://arxiv.org/abs/2612.03431)

## Paper citations / 论文引用

- **OpenAlex：** [1 citations / 次引用](https://openalex.org/W7242446615)
- **DOI：** [10.48550/arxiv.2612.03431](https://doi.org/10.48550/arxiv.2612.03431)
- **Fetched (UTC) / 采集时间：** 2026-12-06T22:43:10Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

### Papers

svlang-sdk (2026-12-02) describes a C++23 compiler SDK that unifies SystemVerilog, UPF, SDC, SystemRDL/IP-XACT and SystemC frontends on a shared design graph. Its relevance to chip-design agents is the native MCP server, which exposes design queries and tooling over incremental snapshots, bounds response sizes, supports cancellable tasks and provides validated transactional edits. The paper also describes C11 and language bindings, LSP, debug and waveform interfaces. Implementation and performance details are reported by the author in the preprint. [Paper](https://arxiv.org/abs/2612.03431)

## 简体中文

### 论文

svlang-sdk（2026-12-02）介绍了一套 C++23 编译器 SDK，将 SystemVerilog、UPF、SDC、SystemRDL/IP-XACT 和 SystemC 前端统一到共享设计图上。它与芯片设计 Agent 直接相关的部分是原生 MCP 服务，可基于增量快照提供设计查询与工具接口，限制响应体积、支持任务取消，并提供经过校验的事务式编辑。论文还介绍了 C11 及多语言绑定、LSP、调试与波形接口。实现和性能细节来自作者的预印本报告。[论文](https://arxiv.org/abs/2612.03431)
