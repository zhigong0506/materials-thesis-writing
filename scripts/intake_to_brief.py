#!/usr/bin/env python3
"""把 intake 表单导出的 JSON 转成 brief.md 骨架（Python 3 标准库，无外部依赖）。

用法:
    python3 intake_to_brief.py intake.json            # 输出到标准输出
    python3 intake_to_brief.py intake.json -o brief.md
    cat intake.json | python3 intake_to_brief.py -   # 从标准输入读取

缺失字段一律写成 [TODO: ...]，不猜测、不代填。
退出码: 0 成功; 1 JSON 解析失败或结构不符; 2 用法或读取错误。
"""
import argparse
import datetime
import json
import sys

SCHEMA = "materials-thesis-intake/v1"

REQUIRED = [
    ("task", "文体与目标"),
    ("venue", "目标学校模板或期刊"),
    ("material", "材料体系与实测成分"),
    ("state_history", "材料状态与完整热史"),
    ("claim", "一句话核心主张"),
    ("evidence_status", "证据状态"),
]

RECOMMENDED = [
    ("gap", "具体缺口及其原因"),
    ("closest_work", "最接近的工作与可核验差异"),
    ("key_observation", "关键观察"),
    ("methods", "制备、表征与测试"),
    ("headline_results", "核心定量结果"),
    ("competing_mechanisms", "竞争机制与区分性观测量"),
    ("scope_limits", "适用范围与边界"),
    ("chapter_interface", "章节接口"),
]

OPTIONAL = [
    ("notation", "符号与相名约定"),
    ("figures", "图表清单与信息任务"),
    ("refs_bib", "已核验参考文献"),
    ("school_format_notes", "学校模板/格式备注"),
    ("language_preference", "语言偏好"),
    ("funding_and_declarations", "基金、致谢与声明"),
    ("revision_history", "版本与返修记录"),
]


def cell(text):
    """Markdown 表格单元格转义。"""
    return text.replace("|", "\\|").replace("\n", "<br>").strip()


def field(data, key, label):
    val = str(data.get(key, "") or "").strip()
    return val if val else f"[TODO: {label}待补充]"


def build(data):
    missing_req = [k for k, _ in REQUIRED if not str(data.get(k, "") or "").strip()]
    missing_rec = [k for k, _ in RECOMMENDED if not str(data.get(k, "") or "").strip()]
    missing_opt = [k for k, _ in OPTIONAL if not str(data.get(k, "") or "").strip()]

    today = datetime.date.today().isoformat()
    out = []
    a = out.append

    a(f"# Brief · {field(data, 'task', '文体与目标')}")
    a("")
    a(f"> 生成时间：{today}　|　来源：{data.get('schema', SCHEMA)}　|　由 `scripts/intake_to_brief.py` 生成")
    a("> 本文件是写作前的确认闸门：请核对第 3、5、6、10 节后，再进入正文起草。")
    a("")

    a("## 1. 任务坐标")
    a("")
    a("| 项 | 内容 |")
    a("|---|---|")
    a(f"| 文体与目标 | {cell(field(data, 'task', '文体与目标'))} |")
    a(f"| 目标模板/期刊 | {cell(field(data, 'venue', '目标学校模板或期刊'))} |")
    a(f"| 语言偏好 | {cell(field(data, 'language_preference', '语言偏好'))} |")
    a("")

    a("## 2. 材料与状态")
    a("")
    a(f"- **材料体系**：{field(data, 'material', '材料体系与实测成分')}")
    a(f"- **状态与热史**：{field(data, 'state_history', '材料状态与完整热史')}")
    a(f"- **符号约定**：{field(data, 'notation', '符号与相名约定')}")
    a("")

    a("## 3. 核心主张")
    a("")
    a(field(data, "claim", "一句话核心主张"))
    a("")

    a("## 4. 证据状态")
    a("")
    a(field(data, "evidence_status", "证据状态"))
    a("")

    a("## 5. 缺口与最接近工作")
    a("")
    a(f"- **缺口**：{field(data, 'gap', '具体缺口及其原因')}")
    a(f"- **最接近工作**：{field(data, 'closest_work', '最接近的工作与可核验差异')}")
    a("")

    a("## 6. 关键观察与核心结果")
    a("")
    a(f"- **关键观察**：{field(data, 'key_observation', '关键观察')}")
    a(f"- **核心结果**：{field(data, 'headline_results', '核心定量结果')}")
    a("")

    a("## 7. 方法与图表")
    a("")
    a(f"- **方法**：{field(data, 'methods', '制备、表征与测试')}")
    a(f"- **图表清单**：{field(data, 'figures', '图表清单与信息任务')}")
    a("")

    a("## 8. 竞争机制")
    a("")
    a(field(data, "competing_mechanisms", "竞争机制与区分性观测量"))
    a("")

    a("## 9. 边界")
    a("")
    a(field(data, "scope_limits", "适用范围与边界"))
    a("")

    a("## 10. 章节接口")
    a("")
    a(field(data, "chapter_interface", "章节接口"))
    a("")

    a("## 11. 章节原型")
    a("")
    a("[TODO: 按 references/archetypes.md 选定 A 实验型 / B 理论建模 / C 计算高通量 / D 期刊与开题，并写出章节骨架]")
    a("")

    a("## 12. Claim map（起草前补全）")
    a("")
    a("| # | 主张 | 证据（图/表/数据/文献） | 等级 | 最强措辞 | 限定条件 | 替代解释 |")
    a("|---|---|---|---|---|---|---|")
    a("| C1 | [TODO] | [TODO] | E? | [TODO] | [TODO] | [TODO] |")
    a("")

    a("## 13. 缺失项清单")
    a("")
    a("### 必需（未填将阻塞起草）")
    if missing_req:
        for k in missing_req:
            label = dict(REQUIRED)[k]
            a(f"- [ ] `{k}` {label}")
    else:
        a("- 无")
    a("")
    a("### 推荐（缺失则以 [TODO] 进入正文并在 report.md 登记）")
    if missing_rec:
        for k in missing_rec:
            label = dict(RECOMMENDED)[k]
            a(f"- [ ] `{k}` {label}")
    else:
        a("- 无")
    a("")
    a("### 可选")
    if missing_opt:
        for k in missing_opt:
            label = dict(OPTIONAL)[k]
            a(f"- [ ] `{k}` {label}")
    else:
        a("- 无")
    a("")

    stats = {
        "required_filled": len(REQUIRED) - len(missing_req),
        "required_total": len(REQUIRED),
        "recommended_filled": len(RECOMMENDED) - len(missing_rec),
        "recommended_total": len(RECOMMENDED),
        "optional_filled": len(OPTIONAL) - len(missing_opt),
        "optional_total": len(OPTIONAL),
        "missing_required": missing_req,
    }
    return "\n".join(out).rstrip() + "\n", stats


def configure_output():
    """Keep CLI diagnostics printable on legacy Windows code pages."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


def main(argv=None):
    configure_output()
    ap = argparse.ArgumentParser(
        description="把 intake 表单导出的 JSON 转成 brief.md 骨架（缺失字段写 [TODO]，不代填）。"
    )
    ap.add_argument("input", help="intake JSON 文件路径，或 - 表示标准输入")
    ap.add_argument("-o", "--output", help="输出文件路径；缺省写标准输出")
    args = ap.parse_args(argv)

    try:
        if args.input == "-":
            raw = sys.stdin.read()
        else:
            with open(args.input, "r", encoding="utf-8") as f:
                raw = f.read()
    except OSError as e:
        print(f"ERROR 无法读取输入：{e}", file=sys.stderr)
        return 2

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"ERROR JSON 解析失败：{e}", file=sys.stderr)
        return 1
    if not isinstance(data, dict):
        print("ERROR JSON 顶层必须是对象（字段名 → 文本）", file=sys.stderr)
        return 1

    text, stats = build(data)

    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        except OSError as e:
            print(f"ERROR 无法写入输出：{e}", file=sys.stderr)
            return 2
    else:
        sys.stdout.write(text)

    print(
        "必需 {required_filled}/{required_total}，推荐 {recommended_filled}/{recommended_total}，可选 {optional_filled}/{optional_total}".format(**stats),
        file=sys.stderr,
    )
    if stats["missing_required"]:
        print("缺少必需字段：" + ", ".join(stats["missing_required"]), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
