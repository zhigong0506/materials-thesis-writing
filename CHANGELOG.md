# Changelog

## v1.2.0 — 2026-12-24 · 去个人化、中文审稿规范、表达库与 100 篇底座

**底座扩充与核验**
- `references/corpus.md` 由 20 篇扩充至 100 条已核验来源，按 A–G 七节组织：A–D 节 #1–#20 学位论文范文（其中 #1–#8、#20 为 L3 全文目录已读）、E 节 #21–#60 新增 40 篇 MIT 材料相关博士论文官方题录（L1，逐条验证可访问）、F–G 节 #61–#100 现行国家标准、中文期刊审稿规范、编辑学文献与开源学术写作参考。
- 严格区分 L1/L2/L3 核验层级，F–G 组社区与编辑学参考不等同于强制国家标准。

**新增参考与专题写作卡**
- `references/review-criteria.md`：中文期刊九维审稿自检清单、审稿意见三层结构与返修接口。
- `references/academic-phrasebank.md`：规范中文引述句式与模糊表达替换表，明确「作者 + 引文 + 条件 + 数值」归属要求。
- `references/writing-standards.md`：GB/T 7713.1—2025、GB/T 7713.2—2022、GB/T 6447—2025、GB/T 7714—2025 等规范总览与冲突裁决顺序。
- `references/literature-review-playbook.md`：他人成果表述、证据矩阵、局限分析与课题意义推导。
- `references/research-design-and-outline.md`：问题树、待检验假说、区分性观测量与章节接口。
- `references/concise-abstract-conclusion-innovation.md`：摘要、结论与创新点的精炼表达。
- `SKILL.md` 路由挂载全部新增参考与专题卡，并将设计原则补入「归属明确」。

**脚本与测试**
- `scripts/check_thesis.py` 升至 1.2.0：新增悬空归属与模糊表述 WARN（「已有研究表明」「观察到」「实验证明」在无引文/明确主语与条件时提示）。
- 单元测试扩至 25 项，覆盖新增规则、跨分句引用豁免边界与豁免情形；`--json` 模式改为纯 JSON 输出，便于 CI 接入。

**去个人化**
- 全面清理 `README.md`、`examples/`、`tests/`、`references/` 中的具体个人研究方向示例与本机技能名称硬耦合，改为通用占位或搭档类型描述；示例统一采用虚构的通用模型体系。

## v1.1.1 — 2026-12-24 · Windows 控制台兼容性与独立性修复

- CLI 输出流启用 `backslashreplace`，在 Windows GBK/CP936 控制台下遇到生僻符号等不可编码字符时转义输出，不再触发 `UnicodeEncodeError`。
- 单元测试显式覆盖 GBK 输出环境；`intake_to_brief.py` 同步加入控制台编码保护。
- 清理 `archetypes.md`、`chapter-playbooks.md` 与 `corpus.md` 对外部搭档技能的写作依据硬耦合；主技能内容可独立运行。
- `examples/intake.example.json` 增加醒目的虚构数据声明。

## v1.1.0 — 2026-12-24 · 首个公开版本

**架构**
- `SKILL.md` 重写：新增「快速开始」与「设计原则」；搭档技能由硬依赖改为可选适配（`references/companions.md`），未安装时按兜底规则运行。
- frontmatter 描述改为自包含，移除对外部技能名称的依赖，补全中英文触发场景。
- `references/chapter-playbooks.md` 新增「返修回复（Response to Reviewers）」与「答辩材料」两张写作卡，补齐 SKILL.md 已列出的文体。
- `references/self-check.md` 同步脚本能力与搭档兜底路径。

**工具**
- 新增 `scripts/intake_to_brief.py`：表单 JSON → `brief.md` 骨架，缺失字段写 `[TODO]` 并生成缺失清单。
- `scripts/check_thesis.py` 升级至 1.1.0：`argparse` 参数（`--json`、`--strict`、`--version`）、重复句检测、Markdown 代码块豁免、套话重叠去重、分级计数摘要；退出码语义不变。
- 新增 `tests/`：18 项 `unittest` 用例覆盖检测规则、豁免、Windows 控制台编码、JSON 输出与退出码。

**文档与示例**
- 新增 `README.md`、`LICENSE`（MIT）、`CHANGELOG.md`。
- 新增 `examples/`：`intake.example.json`、`brief.example.md`、`report.example.md`（均标注为虚构格式示例）。

## v1.0.0 — 2026-12-24 · 内部初版

- 建立 20 篇已核验材料学优秀博士论文范文库（`references/corpus.md`，L1–L3 核验层级）。
- 提出 A/B/C/D 四种结构原型（`references/archetypes.md`）。
- 建立 E0–E3 + P 证据阶梯与中英措辞阶梯（`references/claim-system.md`）。
- 提供 21 字段离线 intake 表单与 `check_thesis.py` 初版。
- 经独立 Agent 三轮复核，关闭全部必须修复项。
