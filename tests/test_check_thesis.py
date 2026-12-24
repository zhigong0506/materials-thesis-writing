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
        code, out = run("# 引言\n\n在 250 °C 保温 100 h 后，β′ 相平均半径由 12 nm 增至 38 nm。\n")
        self.assertEqual(code, 0)
        self.assertIn("ERROR=0", out)

    def test_ai_cliche_is_error(self):
        code, out = run("随着镁合金日益受到广泛关注，其高温性能成为研究热点。\n")
        self.assertEqual(code, 1)
        self.assertIn("AI 套话", out)

    def test_overclaim_is_warn_and_strict_fails(self):
        text = "Ca 添加使 250 °C 持久强度显著提高。\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertIn("WARN", out)
        code2, _ = run(text, "--strict")
        self.assertEqual(code2, 1)

    def test_placeholder_is_note(self):
        code, out = run("抗拉强度为 [TODO: 补 250 °C 数据] MPa。\n")
        self.assertEqual(code, 0)
        self.assertIn("NOTE", out)
        self.assertIn("占位符", out)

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
        text = "已有研究[1-3]给出该趋势。\n\n[1] A\n[2] B\n[3] C\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertNotIn("未被正文引用", out)
        self.assertNotIn("未在文献表找到", out)

    def test_missing_citation_is_warn(self):
        text = "已有研究[1,4]给出该趋势。\n\n[1] A\n[2] B\n"
        code, out = run(text)
        self.assertEqual(code, 0)
        self.assertIn("参考文献未被正文引用", out)
        self.assertIn("正文引用未在文献表找到", out)

    def test_fenced_code_is_ignored(self):
        text = "正文正常。\n\n```\n随着镁合金日益受到广泛关注。\n```\n"
        code, out = run(text)
        self.assertEqual(code, 0)

    def test_backtick_example_is_masked(self):
        code, out = run("不要写 `显著提高` 这类无数字表述。\n")
        self.assertEqual(code, 0)
        self.assertIn("WARN=0", out)
        self.assertNotIn("WARN ", out)

    def test_duplicate_sentence_is_warn(self):
        s = "在 250 °C 保温 100 h 后析出相平均半径明显增大并伴随硬度下降。"
        code, out = run(s + "\n\n" + s + "\n")
        self.assertEqual(code, 0)
        self.assertIn("重复句", out)

    def test_json_output(self):
        code, out = run("随着镁合金日益受到广泛关注。\n", "--json")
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
