# ChatFCM: Comprehension-Synthesis Decoupling for LLM-Based Functional Coverage Model Generation

<!-- metadata
{
  "id": "chatfcm",
  "title": "ChatFCM: Comprehension-Synthesis Decoupling for LLM-Based Functional Coverage Model Generation",
  "name": "ChatFCM",
  "direction": "verification-debugging",
  "date": "2026-11",
  "date_basis": "source",
  "tags": ["verification", "testbench", "specification", "tool-use", "evaluation"],
  "types": ["paper"],
  "links": [
    {"label": "ChatFCM paper (ICCAD 2026, author host)", "url": "https://lesliepy99.github.io/papers/ICCAD26-ChatFCM.pdf", "kind": "paper"},
    {"label": "Author publication list", "url": "https://lesliepy99.github.io/", "kind": "source"}
  ],
  "related": ["covr", "assertllm-agent", "hwe-bench-bug-repair"],
  "also_in": [],
  "summary": [
    "Decouples design comprehension from synthesis when generating functional coverage models with LLMs, deployed on an industrial LPDDR5/5X verification flow.",
    "用 LLM 生成功能覆盖模型时把设计理解与综合解耦，并在工业级 LPDDR5/5X 验证流程中落地。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-11
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Verification / 验证](../tags/verification.md) · [Testbench / 测试平台](../tags/testbench.md) · [Specifications / 规格推断](../tags/specification.md) · [Tool use / 工具调用](../tags/tool-use.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [ChatFCM paper (ICCAD 2026, author host)](https://lesliepy99.github.io/papers/ICCAD26-ChatFCM.pdf)
- **Source / 原始来源：** [Author publication list](https://lesliepy99.github.io/)

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。

## Related resources / 相关资源

- [CovR](../../resources/verification-debugging/covr.md)
- [AssertLLM-Agent](../../resources/verification-debugging/assertllm-agent.md)
- [HWE-Bench · Bug repair](../../resources/verification-debugging/hwe-bench-bug-repair.md)
<!-- resource:end -->

## English

**ChatFCM** (ICCAD 2026; Yuan Pu et al., CUHK / BUPT / CXMT) tackles functional coverage model generation — writing the executable model that defines what "covered" means for a design — with LLMs. Its central idea is **comprehension–synthesis decoupling**: instead of asking one model to understand the specification and emit the coverage model in a single leap, the flow separates understanding the design from synthesizing the model, so that each step can be grounded and checked. The paper is listed in the author's [publication list](http://lesliepy99.github.io/) and the [full PDF](https://lesliepy99.github.io/papers/ICCAD26-ChatFCM.pdf) is hosted by the first author.

The work was presented in the 2026 Future Chip Forum talk by Bei Yu on verification agents, where it was reported as deployed on an industrial LPDDR5/5X production verification flow. The forum slides describe it as part of a broader "formal semantic intermediate layer × verification loop" research line from the same team, alongside [SGLayout](../physical-design/slayout.md) and FormalPCell. Detail beyond the paper title, venue and author list is taken from the forum slides and should be checked against the PDF for exact figures.

## 简体中文

**ChatFCM**（ICCAD 2026；蒲渊等，香港中文大学 / 北京邮电大学 / 长鑫存储）研究用 LLM 生成**功能覆盖模型**——即定义设计“覆盖到什么程度”的可执行模型。其核心思路是**理解与综合解耦**：不让单个模型一步到位地既理解规格又产出覆盖模型，而是把「理解设计」与「合成模型」分开，让每一步都可落地、可核查。论文收录于[作者主页的发表列表](http://lesliepy99.github.io/)，[完整 PDF](https://lesliepy99.github.io/papers/ICCAD26-ChatFCM.pdf)由第一作者托管。

该工作在 2026 未来芯片论坛余备的验证智能体报告中介绍，据报告已在工业级 LPDDR5/5X 产线验证流程中落地。论坛幻灯片将其描述为同一团队「形式化语义中间层 × 验证闭环」研究路线的一部分，与 [SGLayout](../physical-design/slayout.md) 和 FormalPCell 同属一条线。除论文标题、会议与作者列表外，更多细节来自论坛幻灯片，具体数字请以 PDF 原文为准。
