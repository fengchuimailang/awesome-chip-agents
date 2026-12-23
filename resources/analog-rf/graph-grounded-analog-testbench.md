# Graph-grounded LLM Agent for Self-evolving Analog Testbench Generation

<!-- metadata
{
  "id": "graph-grounded-analog-testbench",
  "title": "Graph-grounded LLM Agent for Self-evolving Analog Testbench Generation",
  "name": "Graph-grounded Analog Testbench Agent",
  "direction": "analog-rf",
  "date": "2026-12-09",
  "date_basis": "source",
  "tags": [
    "analog-rf",
    "verification",
    "testbench",
    "simulation",
    "memory",
    "evaluation"
  ],
  "types": [
    "paper"
  ],
  "links": [
    {
      "label": "Original paper",
      "url": "https://arxiv.org/abs/2612.14480",
      "kind": "paper"
    }
  ],
  "related": [],
  "also_in": [
    "verification-debugging"
  ],
  "summary": [
    "Generates analog testbenches using circuit graphs, simulator-guided revisions and cross-circuit verification experience.",
    "结合电路图表示、仿真反馈修订与跨电路验证经验，生成模拟电路测试平台。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12-09
- **Date basis / 日期依据：** Date recorded in the linked source / 日期沿用所链接来源的记录
- **Type / 类型：** Paper / 论文
- **Direction / 方向：** Analog and RF Design / 模拟与 RF 电路
- **Tags / 标签：** [Analog / RF / 模拟 / RF](../tags/analog-rf.md) · [Verification / 验证](../tags/verification.md) · [Testbench / 测试平台](../tags/testbench.md) · [Simulation / 仿真](../tags/simulation.md) · [Memory / experience / 记忆与经验](../tags/memory.md) · [Evaluation / 评测](../tags/evaluation.md)

## Links / 相关链接

- **Paper / 论文：** [Original paper](https://arxiv.org/abs/2612.14480)

## Paper citations / 论文引用

- **OpenAlex：** [0 citations / 次引用](https://openalex.org/W7250142059)
- **DOI：** [10.48550/arxiv.2612.14480](https://doi.org/10.48550/arxiv.2612.14480)
- **Fetched (UTC) / 采集时间：** 2026-12-14T06:14:59Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

**Repository / 仓库：** No related public repository link recorded / 暂未记录相关公开仓库链接。
<!-- resource:end -->

## English

The paper constructs a hierarchical graph combining circuit structure with verification semantics, then organizes analog testbench generation as a finite-horizon Markov decision process. Simulator-guided revisions preserve verified KPI progress, while stored trajectories supply compatible decision priors for subsequent circuits with fixed model parameters.

The authors report evaluation on 32 target circuits with six historical circuits and three LLM backends. Average verified KPI coverage reaches 76.42% with five model calls. At ten calls, growing historical experience raises coverage from 78.25% to 86.43%. These are author-reported results. Reproduction requires HSPICE, the relevant model services and experimental materials.

The date follows the first arXiv submission on 9 December 2026. The arXiv record lists acceptance to the AAAI 2027 Main Technical Track.

## 简体中文

论文构建融合电路结构与验证语义的层次图，并将模拟电路测试平台生成组织为有限时域马尔可夫决策过程。Agent 根据仿真反馈迭代修订，保留已验证的 KPI 进展，并从历史轨迹中提取适用于后续电路的决策经验，模型参数保持固定。

作者使用 6 个历史电路、32 个目标电路与 3 种 LLM 后端进行评测，报告在 5 次模型调用下平均已验证 KPI 覆盖率达到 76.42%；在 10 次调用下，积累历史经验使覆盖率从 78.25% 提高到 86.43%。以上为作者报告的结果，复现需要 HSPICE、相应模型服务与实验材料。

日期采用首次提交 arXiv 的 2026 年 12 月 9 日。arXiv 页面注明论文获 AAAI 2027 主技术赛道录用。
