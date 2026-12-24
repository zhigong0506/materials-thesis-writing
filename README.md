<div align="center">

# Materials Thesis Writing

**Evidence-calibrated writing infrastructure for materials science theses and manuscripts.**

材料学硕博论文写作系统 · 让每一条主张，都站在证据之上

[![License](https://img.shields.io/badge/License-MIT-1f4e79.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.8%2B-1f4e79?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-2e7d32)
![Version](https://img.shields.io/badge/version-1.1.1-0f766e)
![Corpus](https://img.shields.io/badge/corpus-20%20verified%20dissertations-b3261e)
![Format](https://img.shields.io/badge/format-Agent%20Skill%20(SKILL.md)-555)

[定位](#定位) · [设计原则](#设计原则) · [工作流](#工作流) · [知识底座](#知识底座20-篇已核验学位论文) · [快速开始](#快速开始) · [脚本](#脚本) · [边界](#适用与边界)

</div>

---

## 定位

面向材料学硕士与博士研究生的**论文写作总控**：覆盖开题报告、学位论文、中文核心与英文 SCI（顶刊及常规期刊）的起草、重构、润色、返修回复与答辩前自检。

它不生产「更像论文」的句子，而是建立一条从 **材料 → 主张 → 证据 → 章节 → 自检** 的闭环：每条主张先定证据等级，再选措辞；每处缺失一律留 `[TODO]`，绝不代填数字、成分、热史或引文。

> 材料学论文的审稿争议，几乎都落在「主张强于证据」。这套系统为这句话而建。

## 为什么不是又一个通用写作提示词

| 通用写作 Skill 的错配 | 本技能的回应 |
|---|---|
| 语料来自 ML/CV 顶会，范式是「方法创新 + benchmark 数字」 | 结构规则来自 20 篇已核验的材料学优秀博士论文目录（实验 / 理论建模 / 计算高通量三类范式） |
| 风格阈值按英文顶会分位数设定，对实验论文过严或过松 | 证据阶梯与中英措辞阶梯按材料学「条件—观测—机制」逻辑重建 |
| 为「显得强」隐藏 Limitations | 温度、时间、成分、试样状态、统计口径与模型假设必须随主张写出 |
| 学位论文与期刊论文混为一谈 | 双轨适配：学位论文重综述深度与可复现性，期刊论文重单篇主张与压缩表达 |

## 设计原则

| 原则 | 含义 |
|---|---|
| **证据先行** | 每条主张先定证据等级（E0–E3 / P），再选措辞；措辞不得高于证据 |
| **语料有据** | 章节骨架与信息顺序来自真实可查的学位论文目录，不来自主观偏好 |
| **零编造** | 数字、成分、热史、仪器参数、相鉴定、DOI 只来自用户或已核验来源，缺失一律 `[TODO]` |
| **双轨兼容** | 学位论文与期刊论文共用证据体系，结构、深度与格式分别适配 |
| **条件显式** | 适用范围与竞争机制是主张的一部分，不是附注 |

## 工作流

```mermaid
flowchart LR
    A["Intake<br/>离线表单 / JSON"] --> B["Brief<br/>确认闸门"]
    B --> C["Claim Map<br/>主张 × 证据 × 等级"]
    C --> D["结构原型<br/>A/B/C/D"]
    D --> E["章节写作卡<br/>起草"]
    E --> F["机械自检<br/>check_thesis.py"]
    F --> G["语义复核<br/>self-check.md"]
    G --> H["Report<br/>TODO · 风险 · 下一步"]
    H -.->|"补数据后复审"| C
```

1. **Intake**：填 `assets/intake_form.html`（离线、自动保存、导出 JSON），或直接口述研究要点。
2. **Brief**：`intake_to_brief.py` 生成 `brief.md` 骨架，缺失项自动列为 `[TODO]`；**用户确认后才写正文**。
3. **Claim Map**：主张、证据、等级、最强措辞、限定条件、替代解释，一张表定清。
4. **结构原型**：A 实验型 / B 理论建模 + 实验双轨 / C 计算高通量 / D 期刊与开题（压缩型）。
5. **起草**：按 `chapter-playbooks.md` 的章节卡写，结果段与讨论段职责分离。
6. **自检**：先跑零依赖脚本，再做语义复核，最后做格式与交付验收。
7. **Report**：交付正文之外附 `report.md`：claim map、全部 `[TODO]`、待补实验、风险与下一版动作。

## 知识底座：20 篇已核验学位论文

`references/corpus.md` 收录 20 篇逐条核验的材料学优秀博士论文，按核验深度分三级：**L3** 全文目录已读、**L2** 扫描版题录已核验、**L1** 官方获奖/出版页已核验。

| 类别 | 代表条目（节选） |
|---|---|
| MIT 机构库博士论文（L3/L2） | Tresa M. Pollock《Creep deformation in nickel base superalloy single crystals》(1989)；I-Wei Chen《Creep cavitation in 304 stainless steel》(1980)；Geoffroy Hautier（高通量正极发现，2011）；Marco Bernardi（2013）；Krystyn J. Van Vliet（2002）；Bud C. Wonsiewicz《Plasticity of magnesium crystals》(1966) 等 9 篇 |
| 全国优秀博士学位论文及提名（L1） | 曾小勤《阻燃镁合金及其阻燃机理研究》（上海交大 / 丁文江）；吕维洁（上海交大 / 张荻）；周涵（上海交大 / 张荻）；黄运华、杨亚、吴渊、侯新梅（北京科技大学）；张政军、沈洋、潘曹峰（清华大学）等 10 篇 |
| 正式出版优博（L3） | 李江伟《新型全无机卤素钙钛矿的材料制备与光电性质研究》（清华大学优秀博士学位论文丛书，2021，ISBN 9787302576150） |

**用法边界**：范文库只作为「章节功能与信息顺序」的证据来源，不是句式模板；写作时禁止连续复用 ≥6 个英文词或整句中文表述。核验日期与逐条链接见 `references/corpus.md`。

## 证据阶梯

| 级别 | 证据类型 | 允许的表述（中 / 英） |
|---|---|---|
| **E0** | 文献共识、教材与标准事实 | 已有研究报道…… / `X reported ...` |
| **E1** | 单一样品、单张显微图、单次测试、相关性或拟合 | 观察到、与……一致、提示 / `is consistent with`, `suggest` |
| **E2** | 独立重复（n 明确）+ 定量统计 + 对照样 | 表明、在……条件下由……提高至…… / `show`, `increase X by Y` |
| **E3** | 竞争机制被可区分观测量排除 + 跨尺度/多方法互证 | 证实、归因于、由……控制 / `demonstrate`, `is controlled by` |
| **P** | 开题/计划阶段的待检验假说 | 拟检验……，判据为…… / `we will test whether ...` |

完整映射、竞争机制表与 claim map 模板见 `references/claim-system.md`。

## 快速开始

### 安装

本技能遵循通用的 `SKILL.md` 目录规范，可被 Claude Code、Codex 及兼容 Agent 直接加载。

```bash
git clone https://github.com/zhigong0506/materials-thesis-writing.git

# Claude Code
cp -r materials-thesis-writing ~/.claude/skills/

# Codex / 通用 Agent Skills
cp -r materials-thesis-writing ~/.agents/skills/

# WorkBuddy
cp -r materials-thesis-writing ~/.workbuddy/skills/
```

### 使用

直接用自然语言提出任务即可触发，例如：

- 「帮我起草硕士学位论文第 3 章，材料是 WE43 + Ca/Zn，数据在 `data/` 下。」
- 「把这段讨论改写成证据等级匹配的措辞，并列出所有 `[TODO]`。」
- 「按 JMA 的格式把这篇学位论文改写成一篇文章，先给 brief。」
- 「审稿意见回来了，帮我写逐条回复。」

或先离线填表：

```bash
# 浏览器打开 assets/intake_form.html，填写后导出 JSON
python3 scripts/intake_to_brief.py intake.json -o brief.md
```

## 脚本

两个脚本均为 **Python 3 标准库、零外部依赖**。

### `scripts/check_thesis.py` — 机械自检

脚本对标准输出与标准错误采用不可编码字符转义策略，Windows 默认 GBK 控制台和 UTF-8 终端均可运行，不要求设置 `PYTHONUTF8`。

```bash
python3 scripts/check_thesis.py 稿件.md
python3 scripts/check_thesis.py 稿件目录 --json --strict
```

检查项：AI 套话、越级措辞、防御性叠加、重复句、占位符登记、图表题注编号顺序与重复、LaTeX 标签引用、正文引用与文献表编号一致性。Markdown 代码块与反引号、中文引号内的反例引用自动豁免。退出码 `0` 无 ERROR / `1` 存在 ERROR（`--strict` 时 WARN 也返回 1）/ `2` 用法或读取错误。

```text
ERROR 稿件.md:12: AI 套话：背景堆砌式开头 | 随着镁合金日益受到广泛关注……
WARN  稿件.md:18: 主张强度：强度形容词，请补数值与条件 | Ca 添加使持久强度显著提高。
NOTE  稿件.md:25: 占位符需在 report.md 登记 | 抗拉强度为 [TODO] MPa。

扫描 1 个文件，ERROR=1，WARN=1，NOTE=1。ERROR 必须修复；WARN/NOTE 逐条判断并写入 report.md。
```

### `scripts/intake_to_brief.py` — 表单 JSON → brief 骨架

```bash
python3 scripts/intake_to_brief.py intake.json -o brief.md
```

缺失字段自动写为 `[TODO: ...]` 并在末尾生成缺失项清单，不猜测、不代填。输出示例见 `examples/brief.example.md`。

### 测试

```bash
python3 -m unittest discover -s tests -v   # 18 项单元测试
```

## 目录结构

```text
materials-thesis-writing/
├── SKILL.md                      # 总控：三步路由、Step 0–5 工作流、7 条硬规则
├── README.md
├── LICENSE
├── CHANGELOG.md
├── references/
│   ├── corpus.md                 # 20 篇范文库、核验层级与目录实证
│   ├── archetypes.md             # A/B/C/D 四种结构原型
│   ├── claim-system.md           # 证据阶梯、措辞阶梯、竞争机制表、claim map
│   ├── intake.md                 # 21 个 intake 字段与输出契约
│   ├── chapter-playbooks.md      # 引言/综述/方法/结果/讨论/结论/摘要/开题/返修/答辩
│   ├── self-check.md             # 机械扫描 → 语义复核 → 格式交付
│   └── companions.md             # 可选搭档技能适配与兜底
├── assets/
│   └── intake_form.html          # 离线中文表单（自动保存、JSON 导入导出）
├── examples/
│   ├── intake.example.json
│   ├── brief.example.md
│   └── report.example.md
├── scripts/
│   ├── check_thesis.py
│   └── intake_to_brief.py
└── tests/
    ├── test_check_thesis.py
    └── test_intake_to_brief.py
```

## 可选搭档

本技能可完全独立运行。若本机同时安装了下列技能，会按分工自动调用；未安装时按 `references/companions.md` 的兜底规则执行：

| 搭档 | 分工 |
|---|---|
| `mg-thesis-mentor` | 镁合金机理、实验设计、测试排障、安全红线 |
| `magnesium-journal-reviewer` | 审稿式预检、GB/T 7714 与学校模板核查、期刊适配 |
| `scientific-manuscript-editor` | 句子级中英润色、去 AI 味、跨章节一致性 |
| `nature-figure` | 论文配图 |

## 适用与边界

**适用**：材料学（金属、无机非金属、复合材料、计算材料）硕博开题报告、学位论文、期刊论文、返修回复与答辩材料。

**边界**：
- 范文库以学位论文为主；期刊格式细节以目标期刊最新指南为准。
- 自检脚本只做机械扫描，证据等级、术语与单位一致性须按 `references/self-check.md` 人工复核。
- 不替代导师、审稿人与领域专家的判断；不输出危化品配比、熔炼保护气体、电解双抛等可执行工艺参数。

## 致谢与渊源

本技能的 intake 表单、claim map 与自检脚本思路受到 [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) 的启发，并针对材料学做了范式、语料与规则的重建；两者无代码或文本复制关系。范文库中的论文版权归原作者与所在机构所有，本仓库仅收录题录信息与公开链接。

## 许可

[MIT](LICENSE) © 2026 zhigong0506
