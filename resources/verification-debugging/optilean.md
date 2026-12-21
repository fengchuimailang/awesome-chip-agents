# OptiLean: Trusted and Scalable Agentic Hardware Optimization under Formal Specifications

<!-- metadata
{
  "id": "optilean",
  "title": "OptiLean: Trusted and Scalable Agentic Hardware Optimization under Formal Specifications",
  "name": "OptiLean",
  "direction": "verification-debugging",
  "date": "2026-12",
  "date_basis": "arxiv-month",
  "tags": ["formal", "verification", "tool-use", "ppa"],
  "types": ["paper", "project"],
  "links": [
    {"label": "OptiLean: Trusted and Scalable Agentic Hardware Optimization under Formal Specifications", "url": "https://arxiv.org/abs/2612.16515", "kind": "paper"},
    {"label": "OptiLean code and selected experiments", "url": "https://github.com/huawei-csl/optilean", "kind": "repository"},
    {"label": "Browser compute-array simulator", "url": "https://huawei-csl.github.io/optilean/", "kind": "source"}
  ],
  "related": ["rtlscout", "verilax", "theoremv"],
  "also_in": ["physical-design"],
  "summary": [
    "Hardware optimization loop whose trusted gate admits only agent designs accompanied by Lean proofs checked against fixed formal specifications.",
    "硬件优化闭环以可信验证门只放行附带 Lean 证明、且对照固定形式规格核验通过的智能体设计。"
  ]
}
-->

<!-- resource:start -->
[English index](../../README.md) · [中文索引](../../README_zh.md) · [Direction](README.md) · [本方向](README_zh.md) · [Tags / 标签](../tags/README.md)

- **Date / 日期：** 2026-12
- **Date basis / 日期依据：** arXiv identifier month; exact first-public day not verified / 按 arXiv 编号月份归档；首次公开的具体日期待核实
- **Type / 类型：** Paper / 论文; Open-source project / 开源项目
- **Direction / 方向：** Verification, Debugging and Specifications / 验证、调试与规格推断
- **Tags / 标签：** [Formal verification / 形式验证](../tags/formal.md) · [Verification / 验证](../tags/verification.md) · [Tool use / 工具调用](../tags/tool-use.md) · [PPA / QoR / PPA / QoR](../tags/ppa.md)

## Links / 相关链接

- **Paper / 论文：** [OptiLean: Trusted and Scalable Agentic Hardware Optimization under Formal Specifications](https://arxiv.org/abs/2612.16515)
- **Repository / 仓库：** [OptiLean code and selected experiments](https://github.com/huawei-csl/optilean)
- **Source / 原始来源：** [Browser compute-array simulator](https://huawei-csl.github.io/optilean/)

## Paper citations / 论文引用

- **OpenAlex：** [1 citations / 次引用](https://openalex.org/W7250277594)
- **DOI：** [10.48550/arxiv.2612.16515](https://doi.org/10.48550/arxiv.2612.16515)
- **Fetched (UTC) / 采集时间：** 2026-12-21T04:30:04Z
- **Indexed in / 收录来源：** arXiv

Exact DOI match in OpenAlex, including arXiv preprints. Counts depend on coverage and paper age; they are not quality scores or evidence of peer review.

按 DOI 精确匹配 OpenAlex，包含 arXiv 预印本。引用量受收录范围和发表时间影响，不代表质量评分或已通过同行评审。

## Repository activity / 仓库动态

| Repository / 仓库 | Stars | Last push (UTC) / 最近推送 | Fetched (UTC) / 采集时间 | Status / 状态 |
| --- | ---: | --- | --- | --- |
| [huawei-csl/optilean](https://github.com/huawei-csl/optilean) | 15 | 2026-12-19T21:30:25Z | 2026-12-21T04:29:38Z | Snapshot / 快照 |

Stars and push times are GitHub API snapshots. A push may update any branch and does not establish a functional release or research quality.

Stars 与推送时间来自 GitHub API 快照；推送可能涉及任一分支，不代表发布了新功能，也不代表研究质量。

## Related resources / 相关资源

- [RTLScout](../../resources/rtl-generation/rtlscout.md)
- [Verilax / NDF](../../resources/physical-design/verilax.md)
- [QiMeng-TheoremV](../../resources/verification-debugging/theoremv.md)
<!-- resource:end -->

## English

[OptiLean](https://arxiv.org/abs/2612.16515) from Huawei Switzerland addresses a failure mode of agentic hardware optimization: LLM agents can optimize digital hardware rapidly, but their designs may exploit gaps in validation and violate specifications. OptiLean adds a trusted verification gate to the optimization loop. An agent proposes an implementation together with a Lean proof; the gate translates the design to Lean, checks the proof against a fixed specification, and admits only verified candidates. To scale verification, the authors extend a Python-based RTL language (Spire) with functional combinators for structured proofs and introduce hierarchical contract composition; Spire's Design DB manages specifications and verification policies and stores admitted designs with their proofs and measurements.

In a 4×4 compute-array case study spanning core and network levels, the authors report improved area and completion time while formally verifying functionality and a bound on the worst-case completion time. The repository demonstrates why the proof gate matters: the C1 simulation-gate winner finishes in 953 cycles under a valid traffic pattern, although its admission tests recorded 948 cycles — a timing-bound violation the simulation gate admitted and the Lean gate catches. A [browser simulator](https://huawei-csl.github.io/optilean/) models the compute array and shows measured completion times alongside applicable Lean-proved bounds. The [code release](https://github.com/huawei-csl/optilean) includes archived runs, contracts and Make targets (`check`, `counterexample`, `verify`, `measure`) that reproduce the tables and replays without a model or API key, using a Docker image with Lean, RTLScout and Spire. These are author-reported results and reproducible artefacts, not independent evaluation.

## 简体中文

[OptiLean](https://arxiv.org/abs/2612.16515) 来自华为瑞士，针对智能体硬件优化的一种失效模式：LLM 智能体能快速优化数字硬件，但其设计可能利用验证漏洞、违反规格。OptiLean 在优化闭环中加入可信验证门：智能体同时提交实现与一份 Lean 证明；验证门把设计翻译成 Lean，对照固定规格检查证明，只放行已验证候选。为扩展验证规模，作者为 Python RTL 语言（Spire）增加用于结构化证明的函数式组合子，并引入层次化契约组合；Spire Design DB 管理规格与验证策略，并将放行设计连同证明与测量一起存档。

在横跨核与网络层级的 4×4 计算阵列案例中，作者报告面积与完成时间改善，同时形式化验证了功能与最坏完成时间上界。仓库展示了证明门的必要性：C1 仿真门冠军设计在合法流量下实际跑 953 周期，而其准入测试记录为 948 周期——这一时序上界违例被仿真门放行、被 Lean 门捕获。[浏览器仿真器](https://huawei-csl.github.io/optilean/)对计算阵列建模，并列展示实测完成时间与适用的 Lean 证明上界。[代码发布](https://github.com/huawei-csl/optilean)包含存档运行、契约与 Make 目标（`check`、`counterexample`、`verify`、`measure`），无需模型或 API key 即可复现表格与回放，Docker 镜像内含 Lean、RTLScout 与 Spire。这些为作者自报结果与可复现产物，并非独立评测。
