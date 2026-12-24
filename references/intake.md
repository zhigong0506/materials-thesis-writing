# 材料学写作 Intake 字段

与 `assets/intake_form.html` 一一对应，导出 JSON 后可直接起草。先读用户已有稿件、数据与笔记，只问真正影响结构的缺口，一次问清。

## 必需字段（6 项）

| 字段 | 内容 | 示例口径 |
|---|---|---|
| `task` | 文体与目标 | 中文硕士学位论文第 3 章 / 英文 SCI 全文 / 开题报告 |
| `venue` | 目标学校模板或期刊 | 本校硕士学位论文模板；目标期刊《金属学报》或 Acta Materialia，或未定 |
| `material` | 材料体系与实测成分 | Ni 基合金 + 微量合金元素，实测 wt.% 与杂质上限 |
| `state_history` | 材料状态与完整热史 | 铸态 → 固溶 → 时效 → 服役温度与时间矩阵 |
| `claim` | 一句话核心主张 | 「在 [温度/时间] 条件下，[合金化元素] 通过抑制 [组织演变] 提升 [目标性能]」 |
| `evidence_status` | 证据状态 | 已完成数据 / 部分数据 / 仅计划；并列出图、表、样本量与重复数 |

## 推荐字段（8 项，缺失时一次询问；不答则留 `[TODO]`）

1. `gap`：具体缺口及其原因（在何成分、何温度/时间窗、何测量定义下前人结论失效）
2. `closest_work`：最接近的 1–2 篇工作与可核验差异（机制、成分、温区、统计口径）
3. `key_observation`：从问题本身得出的关键观察，而非方法罗列
4. `methods`：制备、表征与测试（仪器、关键采集设置、数据处理、标准版本）
5. `headline_results`：1–2 个能支撑主张的定量结果，附条件与离散性
6. `competing_mechanisms`：至少两个候选机制与区分性观测量
7. `scope_limits`：成分、温区、时间窗、试样取向、统计与模型假设的边界
8. `chapter_interface`：本章与上一章、下一章的逻辑接口

## 可选字段（折叠）

`notation`（符号与相名约定）、`figures`（图表清单与信息任务）、`refs_bib`（已核验文献）、`funding_and_declarations`、`school_format_notes`（页眉页码、图表公式、参考文献规范）、`language_preference`、`revision_history`。

## 输出契约

- 任何缺失字段不猜、不补写数字或引文，统一记 `[TODO: ...]`。
- 表单导出的 JSON 可直接运行 `python3 scripts/intake_to_brief.py intake.json -o brief.md` 生成 `brief.md` 骨架，缺失项自动列为 `[TODO]` 与缺失清单。
- 起草前先输出 `brief.md` 或等价摘要：主张、证据状态、缺口、章节原型、claim map；用户确认后再写正文。
- 交付正文之外附 `report.md`：claim map、全部 `[TODO]`、待补实验/数据、竞争机制表、风险与下一步。
