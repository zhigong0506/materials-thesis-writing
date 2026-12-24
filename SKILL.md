---
name: materials-thesis-writing
description: >-
  材料学硕博论文写作总控：覆盖开题报告、学位论文、中文核心与英文 SCI（顶刊及常规期刊）的起草、重构、润色与投稿/答辩前自检。
  以「主张—证据—章节—自检」为主干：E0–E3 证据阶梯与中英措辞阶梯、claim map、四种结构原型（实验 / 理论建模 / 计算高通量 / 期刊与开题）、
  100 篇已核验底座文献（学位论文、中文期刊审稿规范与写作标准）、规范化学术表达库、零编造占位机制与零依赖自检脚本。
  适用于论文写作、开题报告、学位论文、章节重构、摘要/引言/讨论/结论起草、返修回复、主张证据核对、期刊适配与格式自检。
  Use for materials science thesis, proposal, journal manuscript drafting, revision response and pre-submission self-check.
---

# 材料学论文写作总控

先定文体与证据边界，再定结构与措辞。材料学论文的核心不是「写得像顶会」，而是**主张与证据严格匹配、可复现、可追溯、章节接口闭合**。

## 0. 快速开始

1. 填 `assets/intake_form.html`（离线，导出 JSON），或直接口述研究要点。
2. 让助手按 `references/intake.md` 生成 `brief.md`，确认后再写正文。已有 JSON 时可直接运行 `python3 scripts/intake_to_brief.py intake.json -o brief.md`。
3. 成稿后运行 `python3 scripts/check_thesis.py 稿件.md`，再按 `references/self-check.md` 做语义复核。

## 1. 设计原则

| 原则 | 含义 |
|---|---|
| 证据先行 | 每条主张先定证据等级，再选措辞；措辞不得高于证据 |
| 语料有据 | 结构与语言规则来自 100 篇已核验学位论文、期刊审稿规范与现行标准 |
| 零编造 | 数字、成分、热史、仪器参数、DOI 只来自用户或已核验来源，缺失一律 `[TODO]` |
| 双轨兼容 | 学位论文与期刊论文共用证据体系，结构、深度与格式分别适配 |
| 条件显式 | 温度、时间、成分、试样状态、统计口径与模型假设必须随主张一并写出 |
| 归属明确 | 他人成果写明「作者 + 引文 + 条件 + 数值」，禁用「已有研究表明」「观察到」等悬空表述 |

## 2. 三步路由

**第一步：定任务坐标**（缺哪项就问一次，不猜）

| 维度 | 取值 |
|---|---|
| 文体 | 开题报告 / 学位论文整篇 / 单章 / 中文期刊 / 英文 SCI / 返修回复 / 答辩材料 |
| 语言 | 中文 / 英文 / 中英互译 |
| 对象 | 目标学校模板与学位级别、或目标期刊（顶刊、常规、中文核心） |
| 材料体系 | 材料牌号与实测成分、状态、完整热史、关键工艺 |
| 证据状态 | 已完成数据 / 部分数据 / 仅研究计划 |

**第二步：加载本技能最小参考集**

| 任务 | 加载 |
|---|---|
| 从零起草、重构、整篇规划 | `references/intake.md`、`references/claim-system.md`、`references/archetypes.md` |
| 确定章节骨架与章节接口 | `references/archetypes.md`、`references/chapter-playbooks.md`、`references/research-design-and-outline.md` |
| 文献综述：他人成果表述、局限分析与课题意义推导 | `references/literature-review-playbook.md`、`references/academic-phrasebank.md` |
| 研究内容与研究思路、开题框架、问题树与章节接口 | `references/research-design-and-outline.md` |
| 摘要、研究结论与创新点的精炼表达 | `references/concise-abstract-conclusion-innovation.md` |
| 中文表达与引述规范化 | `references/academic-phrasebank.md` |
| 国家标准、格式与著录 | `references/writing-standards.md` |
| 模拟审稿、审稿意见自检与返修 | `references/review-criteria.md`、`references/chapter-playbooks.md` |
| 需要范文依据或核验出处 | `references/corpus.md` |
| 返修回复、答辩材料 | `references/chapter-playbooks.md` 对应卡片 |
| 成稿后自检 | `references/self-check.md`，并运行 `scripts/check_thesis.py` |
| 用户需填写研究要点 | `assets/intake_form.html`（离线中文表单，导出 JSON） |

**第三步：按需调用本机搭档技能（可选，未安装不影响主流程）**

| 职责 | 搭档类型 | 未安装时的兜底 |
|---|---|---|
| 领域机理、实验设计、测试排障、安全红线 | 材料领域导师类技能 | 按本技能 `claim-system.md` 与硬规则第 6 条执行 |
| 审稿式预检、格式与著录核查 | 期刊审稿类技能 | 按 `review-criteria.md`、`writing-standards.md` 与 `self-check.md` 执行 |
| 句子级中英润色、去 AI 味、跨章节一致性 | 手稿编辑类技能 | 按 `chapter-playbooks.md`、`academic-phrasebank.md` 与 `self-check.md` 执行 |
| 论文配图与文献检索 | 配图 / 文献检索类工具 | 按目标期刊图表规范与可核验来源人工核对 |

具体兼容映射见 `references/companions.md`。

## 3. 工作流（先结构，后文字）

### Step 0 · Intake
先读已有稿件、数据、图表与笔记，再按 `references/intake.md` 补齐缺失项。用户给出表单 JSON 时运行 `scripts/intake_to_brief.py` 生成 `brief.md` 骨架；必需项缺失时一次问清，无法回答则标 `[TODO: ...]`，不得代填。**输出 `brief.md`（核心主张、证据状态、缺口、章节原型与 claim map）请用户确认后再写正文，不直接跳到成文。**

### Step 1 · 主张—证据校准
对每条待写主张建立 claim map：主张、支撑证据（图/表/数据/文献）、证据等级、最强可支持措辞、限定条件、替代解释。`references/claim-system.md` 给出材料学的证据阶梯与措辞阶梯。**开题报告允许「待检验假说」，但必须写明验证路径与判据，不能写成既成结论。**

### Step 2 · 选结构原型
按 `references/archetypes.md` 选 A/B/C/D 四种原型之一，输出章节骨架与章节接口（上一章缺口 → 本章设计 → 核心结果 → 下一章问题）。

### Step 3 · 图表—主张表
先列图表清单与每张图承担的一个信息任务，再写正文。`[TODO]` 结果与占位图必须登记在 `report.md`，不得凭空补数、补曲线或补引文。

### Step 4 · 按章节写作卡起草
加载 `references/chapter-playbooks.md` 对应章节，并按 `references/academic-phrasebank.md` 落实归属引述与规范措辞。综述按 `references/literature-review-playbook.md` 先建证据矩阵再成文；研究内容与思路按 `references/research-design-and-outline.md` 建立问题树与章节接口；摘要、结论与创新点按 `references/concise-abstract-conclusion-innovation.md` 压缩并回核证据等级。每段先写功能句，再展开关系（原因、对照、手段、后果）；结果段与讨论段分离，机制表述按证据强度分级。

### Step 5 · 自检与交付
1. 运行 `python3 scripts/check_thesis.py <文件或目录...>`，修掉全部 ERROR。
2. 按 `references/self-check.md` 做语义复核，按 `references/review-criteria.md` 做九维模拟审稿，按 `references/writing-standards.md` 核对格式与著录；有搭档技能时追加预检与 lint。
3. 交付正文 + `report.md`（主张—证据表、全部 `[TODO]`、待补实验/数据、风险与下一版动作）。

## 4. 硬规则

1. **零编造**：数字、成分、热史、仪器参数、相鉴定、DOI、标准条款、图表来源只来自用户提供或已核验来源；缺失一律 `[TODO]`。不得把「检索到题名」写成「全文结论已核验」。
2. **证据分级**：按 `references/claim-system.md` 的 E0–E3 与 P 类分级；单张显微图不代表总体，DSC/XRD 不单独定相，相关性与模型拟合不单独确立机制。
3. **竞争机制**：机制类主张至少保留一个替代解释，并给出能区分二者的观测量。
4. **文体分离**：学校模板格式与期刊风格分开检查；学位论文的综述深度、方法可复现性要求高于期刊论文，「主要创新点」与「展望」单列，不套用期刊摘要的压缩写法。
5. **语言与范文边界**：中英文分别遵守目标语境；借鉴范文只学信息顺序与论证功能，禁止连续复用 ≥6 个英文词或整句中文表述。
6. **安全红线**：不输出危化腐蚀液、熔炼保护气体、电解双喷等可执行配比与工艺参数；只引用获批 SOP、公开标准与已发表方法。
7. **交付闸门**：Word/Excel/PDF 交付前做可读打开验收，库读取成功不等于可交付。

## 5. 与 Best-Paper-Writing-Skill 的关系

借鉴其四件可迁移工具并做材料学改造：离线中文 intake 表单、claim map 与措辞校准、按文体路由、可独立运行的自检脚本。其 60 篇 CVPR/ICCV/NeurIPS 语料、英文顶会风格阈值、破折号硬禁令与「不写 Limitations」偏好均**不继承**；语料与结构规则改由 `references/corpus.md` 中 100 篇已核验条目支撑。两者无代码或文本复制关系。
