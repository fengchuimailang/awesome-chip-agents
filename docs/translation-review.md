# 中文名核实清单 / Chinese label review list

本清单列出尚未补中文名的实体。图谱坚持 evidence-backed：没有可靠中文来源就保留原文，绝不据账号名或拼音署名猜测汉字。已补中文名的实体见 `data/labels-zh.json`（每条附原始依据）。

This list records entities still without a reviewed Chinese name. The graph is evidence-backed: without a reliable source, original names are kept and Chinese characters are never guessed from an account handle or a romanized author name. Labels already translated are in `data/labels-zh.json`, each with primary evidence.

## 已补中文（已完成，供复核）/ Translated (done, for re-check)

| 实体 ID | 英文 | 中文 | 依据 |
| --- | --- | --- | --- |
| person:haoxing-ren | Haoxing Ren | 任昊星 | 上海交通大学新闻网 / IEEE Fellow 报道 |
| person:wenji-fang | Wenji Fang | 方闻绩 | 本人学术主页 fangwenji.github.io 自述「Wenji Fang (方闻绩)」 |
| person:correctrtl:fd7f8d550f95<br>person:openllm-rtl:fd7f8d550f95<br>person:rtl-benchls:fd7f8d550f95<br>person:siliconbench:fd7f8d550f95 | Liu, Shang | 刘尚 | 本人学术主页 devinshang.github.io 标题「Shang Liu 刘尚」+ 4 篇论文作者块一致 |
| person:openllm-rtl:eeeacb301114 | Lu, Yao | 陆瑶 | 本人学术主页 norayaolu.github.io 标题「Yao LU (陆瑶)」+ OpenLLM-RTL 作者块 |
| organization:nvidia-research | NVIDIA Research | NVIDIA 研究中心 | NVIDIA 官网中文研究页 |
| organization:github:18461506 | Tencent | 腾讯 | 腾讯官方网站 |
| organization:github:3189299 | Xilinx | 赛灵思 | AMD 官方中文新闻稿 |
| organization:github:40383298 | esl-epfl | EPFL 嵌入式系统实验室 | EPFL 官方实验室页 |
| organization:github:81861363 | pku-liang | 北京大学梁云研究组 | GitHub 组织描述 + 研究组主页 |
| organization:github:100740227 | Keio-CSG | 庆应义塾大学计算与传感研究组 | 研究组官方站点 |

## 机构待核实 / Organizations to verify

以下 24 个是 GitHub 组织账号名。多数是实验室/项目缩写，中文社区通常沿用英文标识；若某组织有官方中文名，请提供名称与来源链接，我按 `data/labels-zh.json` 的格式补入。

ABKGroup, aprilaihub, arx-lab, AUCOHL, cascode-ai, chipweaver, circuitnet, eelab-dev, embeddedci-com, facebookexperimental, frontiereval, HPAI-BSC, hsc-research, huawei-csl, lamda-bbo, Neosyn-Logic, NoetixAI, OpenROAD-Assistant, sharc-lab, slic-agent, stable-lab, ted-team, The-OpenROAD-Project, XS-MLVP

特别说明：
- `huawei-csl`、`facebookexperimental`、`Xilinx` 这类账号带有公司前缀，但账号本身是具体团队/实验室，直接译成公司名会丢失身份信息。Xilinx 已按官方中文名补为"赛灵思"；其余建议保留或由你确认。
- `The-OpenROAD-Project`、`circuitnet` 等是项目名称，通常不翻译。

## 人物卡片 / Person cards

人物卡片分两层，都由已记录的关系和 primary 证据支撑，都**不按姓名合并**：

**第一层 · 审阅身份卡（4 张）**：由经过审阅的 `SAME_AS` 身份映射支撑，把同一人的多篇论文署名节点聚合到一张卡，每条映射附 primary 证据（ORCID 作品匹配、本人主页或权威书目记录）。

| 规范人物 | 聚合署名数 | 依据 | 中文名 |
| --- | ---: | --- | --- |
| Haoxing Ren / 任昊星 | 2 | ORCID + 论文作者块 | 已补 |
| Wenji Fang / 方闻绩 | 5 | 本人主页 + 5 篇论文作者块一致 | 已补 |
| Felix Arnold | 3 | dblp 同一 pid + 华为苏黎世团队 3 篇一致作者块 | 保留英文 |
| Ryan Amaudruz | 3 | 华为 CSL 官网 + 同一团队 3 篇一致作者块 | 保留英文 |

Felix Arnold / Ryan Amaudruz 是西方姓名，无可靠中文译名，按证据原则两个语言槽位都保留英文。

**第二层 · 论文署名卡（262 张）**：每个按论文隔离的署名节点一张卡，用它的 `AUTHOR_OF` 边（`citation_author` primary 证据）聚合，限定于单篇论文。已被审阅身份卡聚合的署名不再重复建卡。这类卡明确标注"未核实身份"，姓名沿用论文原文，同名署名保持为多张独立卡。建卡不需要 `SAME_AS`——`AUTHOR_OF` 本身就是证据关系；`SAME_AS` 只用于把署名"升级"为已核实身份。

## 人物待核实 / People to verify

262 张署名卡覆盖全部论文署名原文，按学术惯例保留英文/拼音，**不自动转汉字、不按姓名合并**。有 22 个署名出现 2 次以上（如 Wang, Jing 出现 3 次），在署名卡层表现为 3 张独立卡；只有查到可靠身份证据才能通过 `SAME_AS` 合并为一张审阅身份卡。

### 本轮查证结果（2026-12-21）

对全部 241 个唯一署名做了来源搜索：**8 个**是西方人名/团队名（`Abi-Karam, Stefan`、`Analog Design Bench Team`、`DeLorenzo, Matthew`、`Garcia-Gasulla, Dario`、`Hermida-Rivera, Ferran`、`Mallasén, David`、`R., Shivaranjani G.`、`The Verkor Team`），本就没有中文名；其余 233 个为拼音署名。逐一搜索本人主页 / 学校官方页后，只有少数在页面上**自报中文名**，已按 primary 证据补入（见上表：刘尚、陆瑶，及此前的方闻绩、任昊星）。

**没有补的署名，按证据原则保留原文**，原因分三类：

1. **主页只写英文名**：如 Qijun Zhang（zqj2333.github.io）、Weidong Cao（GWU 官方页）、Rongqian Chen（chenrongqian.com）、Zhongzhi Yu、Grace Li Zhang——主页/机构页可靠，但未写中文名，不能据拼音猜汉字。
2. **同名歧义**：如 Jing Wang，检索到的是 HKUST 信息系统学院教授「王靜」，与 EDA 论文作者并非同一人，不能套用。
3. **查不到可靠来源**：多数博士生没有公开个人主页，或从署名串无法定位到确定的人。

特别说明：`Liu, Shang` 的 4 个署名节点按署名串共享同一 hash，本轮逐一核对了 4 篇论文（CorrectRTL / OpenLLM-RTL / RTL-BenchLS / SiliconBench）作者块，均与刘尚主页论文列表一致，且同属 HKUST 谢志尧组、与方闻绩共现，才补中文名。搜索中出现的 `liushangnoname.github.io`（Imperial College 做 RL 的 Shang Liu，中文「刘上」）是同名不同人，**未采用**。

### 如何继续补

若要补某位作者，请提供：**本人主页或学校/机构官方页链接**（页面需明确写出中文名）+ 中文姓名。我按 `data/labels-zh.json` 格式补入，英文槽位须与采集署名逐字一致。同名作者按论文隔离，不按姓名合并。全部署名清单可从 `site/src/generated/catalog.json` 的 `people`（`card_kind: signature`）导出，各自的论文证据链接见 `data/graph-sources.json` 的 `authors:*` 快照。
