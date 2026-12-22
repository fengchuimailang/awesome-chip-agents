# Introducing OpenAI Voyager

<!-- metadata
{
  "id": "openai-voyager-chip-design-2026",
  "title": "Introducing OpenAI Voyager",
  "name": "OpenAI Voyager chip-design results",
  "direction": "architecture-hls-codesign",
  "date": "2026-12-21",
  "date_basis": "source",
  "tags": ["news", "risc-v", "rtl", "evaluation", "vendor-report"],
  "types": ["news"],
  "links": [
    {
      "label": "OpenAI Voyager announcement and chip-design evaluations",
      "url": "https://openai.com/index/voyager/",
      "kind": "source"
    }
  ],
  "related": [],
  "also_in": ["rtl-generation", "board-system-design"],
  "summary": [
    "Reports GPT-Ada evaluations on specification-to-RTL RV64GC CPU design, GDPx chip-design tasks and PCB placement and routing through the Voyager partner program.",
    "介绍 Voyager 合作计划中 GPT-Ada 从规格生成 RV64GC CPU RTL、完成 GDPx 芯片设计任务及 PCB 布局布线的评测结果。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-21
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** News / announcement / 新闻 / 公告
- **Direction / 方向：** Architecture, HLS and Hardware/Software Co-design / 架构探索、HLS 与软硬件协同设计
- **Tags / 标签：** [Announcement / 公告](../tags/news.md) · [RISC-V / RISC-V](../tags/risc-v.md) · [RTL / RTL](../tags/rtl.md) · [Evaluation / 评测](../tags/evaluation.md) · [Vendor-reported / 厂商报告](../tags/vendor-report.md)

## Links / 相关链接

- **Source / 原始来源：** [OpenAI Voyager announcement and chip-design evaluations](https://openai.com/index/voyager/)
- **Paper / 论文：** No separate paper link recorded / 暂未记录独立论文链接。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

OpenAI's 21 December 2026 Voyager announcement describes GPT-Ada generating RTL for a 64-bit RV64GC CPU from written specifications, choosing its microarchitecture and using EDA tools and Spike-based simulation for evaluation. OpenAI reports that 90% of designs at maximum reasoning effort met its functional, area and performance criteria. Passing designs averaged 5.0× the reference core's estimated throughput, calculated from simulated instructions per cycle and estimated clock speed. The announcement also reports 37.1 on GDPx chip-design tasks in persistent mode and results on Diode's PCB Gym placement-and-routing benchmark. These are vendor-reported evaluations. Voyager initially provides access through selected company and research partnerships.

## 简体中文

OpenAI 于 2026 年 12 月 21 日发布 Voyager 公告，介绍 GPT-Ada 根据书面规格生成 64 位 RV64GC CPU 的 RTL，自行选择微架构，并使用 EDA 工具与基于 Spike 的仿真进行评测。OpenAI 报告，在最高推理强度下，90% 的设计满足其功能、面积和性能要求。通过评测的设计平均估算吞吐量达到参考核心的 5.0 倍，该指标由仿真得到的每周期指令数与估算时钟频率计算。公告还报告了 persistent 模式下 GDPx 芯片设计任务得分 37.1，以及 Diode PCB Gym 布局布线基准的结果。以上均为厂商报告的评测数据。Voyager 初期通过选定的企业和研究合作伙伴提供访问。
