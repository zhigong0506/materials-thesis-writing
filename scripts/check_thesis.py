#!/usr/bin/env python3
"""材料学论文写作机械自检（Python 3 标准库，无外部依赖）。

用法:
    python3 check_thesis.py <file.md|file.tex|file.txt|dir> [...]
    python3 check_thesis.py 稿件.md --json
    python3 check_thesis.py 稿件.md --strict

检查项:
    AI 套话、悬空归属与模糊表述、越级措辞、防御性叠加、占位符登记、重复句、
    图表题注编号顺序与重复、LaTeX 图表标签引用、正文引用与文献表编号一致性、
    结果与讨论合并提示。
退出码:
    0 无 ERROR；1 存在 ERROR（--strict 时存在 WARN 也返回 1）；2 用法、文件缺失或读取错误。
"""
import argparse
import json
import os
import re
import sys

__version__ = "1.2.0"


def configure_output():
    """Keep diagnostics from crashing on legacy Windows code pages.

    Preserve the interpreter-selected encoding where possible, but escape any
    glyph that the active console code page cannot represent (e.g. Greek or
    symbol characters outside the console code page).
    """
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


EXT = (".md", ".tex", ".txt", ".markdown")

AI_CLICHE = [
    (r"随着.{0,18}(日益|不断).{0,12}(关注|发展|提高)", "背景堆砌式开头"),
    (r"(受到|引起).{0,12}(广泛|越来越多).{0,6}关注", "空泛重要性声明"),
    (r"(成为|是).{0,10}(研究)?热点", "空泛重要性声明"),
    (r"鲜有报道|文献报道较少|研究尚不系统", "未给证据的缺口声明"),
    (
        r"extensive experiments demonstrate|comprehensive experiments|plays an important role|"
        r"has attracted increasing attention|delve into|paradigm shift|unlock the potential",
        "英文 AI 套话",
    ),
]

OVERCLAIM = [
    (r"显著提高|大幅提升|明显改善|极大提升", "强度形容词，请补数值与条件"),
    (r"(首次(?!出现)|首创|国际领先|填补空白)", "首创类主张需核验范围与原始来源"),
    (r"\b(prove|proven|state-of-the-art|unprecedented|novel and effective)\b", "英文越级措辞，核对证据等级"),
]

DEFENSIVE = [
    (r"(可能|或许|一定程度上).{0,25}(可能|或许|一定程度上)", "连续弱化叠加"),
    (r"(it should be noted that|it is worth noting that)", "防御性套语"),
]

# 中文归属与表述规范（对应 references/academic-phrasebank.md）
# 机械提示：按分句核对，分句内无文献编号、且「观察到」缺少明确主语与条件时给出 WARN。
VAGUE_ATTRIBUTION = [
    (
        re.compile(r"已有研究表明|已有研究显示|已有研究发现|大量研究表明|前人研究表明|相关研究表明"),
        "归属悬空：请写明作者 + 引文 + 条件 + 数值",
    ),
    (
        re.compile(r"观察到"),
        "表述不清：请写明观测主体、方法与条件，改用「测得/表明/显示」",
    ),
    (
        re.compile(r"实验证明"),
        "「证明」逻辑过强：改用「实验结果表明」",
    ),
]
OBS_SUBJECT = re.compile(r"本研究|本文|图\s*\d|表\s*\d|Fig\.|Table|等\[")
OBS_CONDITION = re.compile(r"在.{1,24}下|条件下|范围内")

PLACEHOLDER = re.compile(r"\[TODO|\bTODO\b|\\todo\{|待补数据|待补图|待核验")
CAPTION_CN = re.compile(r"^\s*(图|表)\s*(\d+)\s*[-–.]\s*(\d+)")
CAPTION_EN = re.compile(r"^\s*(?:Fig\.|Figure|Table|Tab\.)\s*(\d+)\s*[.–-]\s*(\d+)", re.I)
LATEX_LABEL = re.compile(r"\\label\{((?:fig|tab):[^}]+)\}")
LATEX_REF = re.compile(r"\\(?:eq)?ref\{((?:fig|tab):[^}]+)\}")
CITATION = re.compile(r"\[([0-9,\s\-–]+)\]")
REFLINE = re.compile(r"^\s*\[([1-9]\d{0,3})\]\s+")
FENCE = re.compile(r"^\s*(```|~~~)")
SENT_SPLIT = re.compile(r"[。！？!?；;]+|\n")
CLAUSE_SPLIT = re.compile(r"[，,；;。！？!?]+")
URL_HINT = re.compile(r"https?://", re.I)
MD_NOISE = re.compile(r"[#>*_`|\-\[\]()]+")


def mask_examples(line):
    """豁免规则文档中置于反引号或中文引号内的反例引用。"""
    return re.sub(r"`[^`]*`|「[^」]*」", lambda m: " " * len(m.group(0)), line)


def parse_citation_group(body):
    nums = set()
    for part in body.split(","):
        part = part.strip().replace("–", "-")
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if 0 < a <= b <= 9999:
                nums.update(range(a, b + 1))
        elif part.isdigit() and 1 <= int(part) <= 9999:
            nums.add(int(part))
    return nums


class Report:
    def __init__(self, quiet=False):
        self.items = []
        self.counts = {"ERROR": 0, "WARN": 0, "NOTE": 0}
        self.quiet = quiet

    def add(self, level, path, lineno, msg, text=""):
        snip = text.strip().replace("\n", " ")[:100]
        self.counts[level] = self.counts.get(level, 0) + 1
        self.items.append(
            {"level": level, "path": path, "line": lineno, "message": msg, "snippet": snip}
        )

    def emit_text(self, level, path, lineno, msg, text=""):
        self.add(level, path, lineno, msg, text)
        if self.quiet:
            return
        snip = text.strip().replace("\n", " ")[:100]
        print(f"{level} {path}:{lineno}: {msg}" + (f" | {snip}" if snip else ""))


def check_file(path, report):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except OSError as e:
        print(f"ERROR 无法读取 {path}: {e}", file=sys.stderr)
        return True

    seen_cap = {"图": {}, "表": {}, "Fig": {}, "Table": {}}
    last_chapter = {"图": 0, "表": 0, "Fig": 0, "Table": 0}
    labels, refs = set(), []
    cited, ref_nums = set(), set()
    sentences = {}
    in_fence = False

    for idx, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        prose = mask_examples(line)
        hit_spans = []
        for pat, label in AI_CLICHE:
            for m in re.finditer(pat, prose, re.I):
                if any(not (m.end() <= a or m.start() >= b) for a, b in hit_spans):
                    continue
                hit_spans.append(m.span())
                report.emit_text("ERROR", path, idx, f"AI 套话：{label}", line)
        for pat, label in OVERCLAIM:
            if re.search(pat, prose, re.I):
                report.emit_text("WARN", path, idx, f"主张强度：{label}", line)
        for pat, label in DEFENSIVE:
            if re.search(pat, prose, re.I):
                report.emit_text("WARN", path, idx, f"语言：{label}", line)
        if PLACEHOLDER.search(line):
            report.emit_text("NOTE", path, idx, "占位符需在 report.md 登记", line)

        for raw_s in SENT_SPLIT.split(prose):
            s = re.sub(r"\s+", "", MD_NOISE.sub("", raw_s))
            if len(s) >= 20 and not URL_HINT.search(raw_s) and not s.startswith("www"):
                sentences.setdefault(s, []).append(idx)
            # 按分句核对归属：跨分句的引用不得豁免本分句的悬空表述
            for clause in CLAUSE_SPLIT.split(raw_s):
                if not clause.strip():
                    continue
                has_cite = bool(CITATION.search(clause))
                for pat, msg in VAGUE_ATTRIBUTION:
                    if not pat.search(clause):
                        continue
                    if has_cite:
                        continue
                    if pat.pattern == "观察到" and OBS_SUBJECT.search(clause) and OBS_CONDITION.search(clause):
                        continue
                    report.emit_text("WARN", path, idx, f"归属/表述：{msg}", line)
                    break
        labels.update(LATEX_LABEL.findall(line))
        refs.extend((idx, r) for r in LATEX_REF.findall(line))

        # 仅对题注定义行检查编号顺序与重复，正文多次引用不报错
        mcn = CAPTION_CN.match(line)
        men = CAPTION_EN.match(line) if not mcn else None
        if mcn:
            kind, ch, num = mcn.group(1), int(mcn.group(2)), int(mcn.group(3))
        elif men:
            kind = "Table" if men.group(0).lower().startswith(("table", "tab.")) else "Fig"
            ch, num = int(men.group(1)), int(men.group(2))
        else:
            kind = None
        if kind:
            last = last_chapter[kind]
            if ch < last:
                report.emit_text("ERROR", path, idx, f"{kind} {ch}-{num} 章节号回退（前为 {kind}{last}）", line)
            elif ch > last:
                last_chapter[kind] = ch
            key = (ch, num)
            if key in seen_cap[kind]:
                report.emit_text(
                    "ERROR", path, idx, f"{kind} {ch}-{num} 题注重复（首见于第 {seen_cap[kind][key]} 行）", line
                )
            else:
                seen_cap[kind][key] = idx

        rm = REFLINE.match(line)
        if rm:
            ref_nums.add(int(rm.group(1)))
        else:
            for cm in CITATION.finditer(line):
                cited.update(parse_citation_group(cm.group(1)))

    for lineno, target in refs:
        if target not in labels:
            report.emit_text("WARN", path, lineno, f"LaTeX 引用无对应 \\label：{target}")

    for s, where in sentences.items():
        if len(where) >= 2:
            report.emit_text("WARN", path, where[1], f"重复句（首见于第 {where[0]} 行）", s[:60])

    if ref_nums:
        uncited = sorted(ref_nums - cited)
        missing = sorted(cited - ref_nums)
        if uncited:
            report.emit_text("WARN", path, 0, f"参考文献未被正文引用：{uncited}")
        if missing:
            report.emit_text("WARN", path, 0, f"正文引用未在文献表找到：{missing}")

    if re.search(r"结果与讨论|Results and Discussion", "".join(lines), re.I):
        report.emit_text("NOTE", path, 0, "结果与讨论合并写法：确认结果段未提前塞入机制解释")
    return False


def iter_files(args, report):
    for a in args:
        if os.path.isdir(a):
            for root, _, files in os.walk(a):
                for fn in sorted(files):
                    if fn.lower().endswith(EXT):
                        yield os.path.join(root, fn)
        elif os.path.isfile(a):
            yield a
        else:
            print(f"ERROR 找不到文件：{a}", file=sys.stderr)
            yield None


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="check_thesis.py",
        description="材料学论文写作机械自检：AI 套话、悬空归属、越级措辞、占位符、图表编号、引用一致性、重复句。",
    )
    ap.add_argument("paths", nargs="*", help="待检查的 .md/.tex/.txt 文件或目录")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出结果（便于接入 CI）")
    ap.add_argument("--strict", action="store_true", help="存在 WARN 时也返回退出码 1")
    ap.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = ap.parse_args(argv)

    if not args.paths:
        ap.print_help()
        return 2

    report = Report(quiet=args.json)
    files = list(iter_files(args.paths, report))
    read_err = False
    for p in files:
        if p is None:
            read_err = True
            continue
        read_err = check_file(p, report) or read_err

    n_files = sum(p is not None for p in files)
    c = report.counts
    if args.json:
        print(
            json.dumps(
                {
                    "version": __version__,
                    "files": n_files,
                    "counts": c,
                    "findings": report.items,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(
            f"\n扫描 {n_files} 个文件，ERROR={c['ERROR']}，WARN={c['WARN']}，NOTE={c['NOTE']}。"
            "ERROR 必须修复；WARN/NOTE 逐条判断并写入 report.md。"
        )
    if read_err:
        return 2
    if c["ERROR"]:
        return 1
    if args.strict and c["WARN"]:
        return 1
    return 0


if __name__ == "__main__":
    configure_output()
    sys.exit(main())
