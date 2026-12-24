"""check_thesis.py 的单元测试：python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "check_thesis.py")


def run(text, *extra, suffix=".md"):
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as f:
        f.write(text)
        path = f.name
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "gbk:backslashreplace"
        p = subprocess.run(
            [sys.executable, SCRIPT, path, *extra],
            capture_output=True,
            text=True,
            encoding="gbk",
            env=env,
        )
        return p.returncode, p.stdout + p.stderr
    finally:
        os.unlink(path)


class CheckThesisTest(unittest.TestCase):
    def test_clean_text_passes(self):
        code, out = run("# 引言\n\n在 [条件] 下保温 [时间] 后，[第二相] 平均半径由 [A] 增至 [B]。\n")
        self.assertEqual(code, 0)
        self.assertIn("ERROR=0", out)

    def test_ai_cliche_is_error(self):
        code, out = run("随着材料科学日益受到广泛关注，其高温性能成为研究热点。\n")
        self.assertEqual(code, 1)
        self.assertIn("AI 套话", out)

    def test_overclaim_is_warn_and_strict_fails(self):
        text = "添加 X 使 [性能指标] 显著提高。\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertIn("WARN", out)
        code2, _ = run(text, "--strict")
        self.assertEqual(code2, 1)

    def test_placeholder_is_note(self):
        code, out = run("[性能指标] 为 [TODO: 补 [条件] 下数据] 单位。\n")
        self.assertEqual(code, 0)
        self.assertIn("NOTE", out)
        self.assertIn("占位符", out)

    def test_vague_attribution_is_warn(self):
        code, out = run("已有研究表明该指标随温度升高而下降。\n")
        self.assertEqual(code, 0)
        self.assertIn("归属悬空", out)

    def test_attributed_claim_is_not_warned(self):
        code, out = run("刘某某等[12]在 [条件] 下测得该指标由 [A] 降至 [B]。\n\n[12] 刘某某等，文献题录\n")
        self.assertEqual(code, 0)
        self.assertNotIn("归属悬空", out)

    def test_bare_observation_is_warned(self):
        code, out = run("观察到第二相尺寸明显增大。\n")
        self.assertEqual(code, 0)
        self.assertIn("表述不清", out)

    def test_observation_with_subject_and_condition_is_not_warned(self):
        code, out = run("图 3 显示，本研究在 [条件] 下测得第二相尺寸由 [A] 增至 [B]。\n")
        self.assertEqual(code, 0)
        self.assertNotIn("表述不清", out)

    def test_citation_in_other_clause_does_not_exempt(self):
        code, out = run("观察到第二相尺寸明显增大，符合文献[12]的报道。\n\n[12] 文献题录\n")
        self.assertEqual(code, 0)
        self.assertIn("表述不清", out)

    def test_citation_in_one_clause_does_not_exempt_another(self):
        code, out = run("已有研究表明[12]强度提升，但实验证明该机制成立。\n\n[12] 文献题录\n")
        self.assertEqual(code, 0)
        self.assertIn("「证明」逻辑过强", out)

    def test_first_occurrence_is_not_overclaim(self):
        code, out = run("缩略语首次出现时给出全称。\n")
        self.assertEqual(code, 0)
        self.assertNotIn("首创类主张", out)

    def test_gbk_console_escapes_unencodable_glyphs(self):
        code, out = run("🧪 样品的尺寸为 [TODO] nm。\n")
        self.assertEqual(code, 0)
        self.assertIn("占位符", out)
        self.assertIn(r"\U0001f9ea", out)

    def test_duplicate_caption_is_error(self):
        text = "图 3-1 显微组织\n\n图 3-1 重复题注\n"
        code, out = run(text)
        self.assertEqual(code, 1)
        self.assertIn("题注重复", out)

    def test_citation_range_matches_reference_list(self):
        text = "已有工作[1-3]给出该趋势。\n\n[1] A\n[2] B\n[3] C\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertNotIn("未被正文引用", out)
        self.assertNotIn("未在文献表找到", out)

    def test_missing_citation_is_warn(self):
        text = "已有工作[1,4]给出该趋势。\n\n[1] A\n[2] B\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertIn("参考文献未被正文引用", out)
        self.assertIn("正文引用未在文献表找到", out)

    def test_fenced_code_is_ignored(self):
        text = "正文正常。\n\n```\n随着材料科学日益受到广泛关注。\n```\n"
        code, out = run(text)
        self.assertEqual(code, 0)

    def test_backtick_example_is_masked(self):
        code, out = run("不要写 `显著提高` 这类无数字表述。\n")
        self.assertEqual(code, 0)
        self.assertIn("WARN=0", out)
        self.assertNotIn("WARN ", out)

    def test_duplicate_sentence_is_warn(self):
        s = "在 [条件] 下保温 [时间] 后第二相平均半径增大并伴随硬度下降。"
        code, out = run(s + "\n\n" + s + "\n")
        self.assertEqual(code, 0)
        self.assertIn("重复句", out)

    def test_json_output(self):
        code, out = run("随着材料科学日益受到广泛关注。\n", "--json")
        self.assertEqual(code, 1)
        data = json.loads(out[out.index("{") :])
        self.assertEqual(data["counts"]["ERROR"], 1)
        self.assertTrue(data["findings"])

    def test_missing_file_returns_2(self):
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "gbk:backslashreplace"
        p = subprocess.run(
            [sys.executable, SCRIPT, os.path.join(ROOT, "no_such_file_xyz.md")],
            capture_output=True,
            text=True,
            encoding="gbk",
            env=env,
        )
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
