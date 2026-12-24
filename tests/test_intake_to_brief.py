"""intake_to_brief.py 的单元测试：python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "intake_to_brief.py")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import intake_to_brief  # noqa: E402


FULL = {
    "schema": "materials-thesis-intake/v1",
    "task": "中文硕士学位论文第 3 章",
    "venue": "校级硕士论文模板",
    "material": "Mg–Y–Nd–Zr 基合金 + 0.5 wt.% Ca（示例）",
    "state_history": "铸态 → 固溶 → 时效 → 250 °C / 100 h 热暴露",
    "claim": "示例主张",
    "evidence_status": "已完成硬度与 TEM 数据，n=3",
    "gap": "示例缺口",
    "closest_work": "示例对照工作",
    "key_observation": "示例观察",
    "methods": "示例方法",
    "headline_results": "示例结果",
    "competing_mechanisms": "M1 与 M2",
    "scope_limits": "200–300 °C",
    "chapter_interface": "承接第 2 章，引出第 4 章",
}


class IntakeToBriefTest(unittest.TestCase):
    def test_full_input_has_no_missing_required(self):
        text, stats = intake_to_brief.build(FULL)
        self.assertEqual(stats["required_filled"], 6)
        self.assertEqual(stats["missing_required"], [])
        self.assertIn("示例主张", text)
        self.assertIn("## 12. Claim map", text)
        self.assertNotIn("[TODO: 一句话核心主张待补充]", text)

    def test_missing_fields_become_todo(self):
        text, stats = intake_to_brief.build({"task": "开题报告"})
        self.assertEqual(stats["required_filled"], 1)
        self.assertIn("material", stats["missing_required"])
        self.assertIn("[TODO: 一句话核心主张待补充]", text)
        self.assertIn("- [ ] `material`", text)

    def test_table_cell_escaping(self):
        text, _ = intake_to_brief.build({"task": "a|b"})
        self.assertIn("a\\|b", text)

    def test_cli_writes_file(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "intake.json")
            dst = os.path.join(d, "brief.md")
            with open(src, "w", encoding="utf-8") as f:
                json.dump(FULL, f, ensure_ascii=False)
            p = subprocess.run(
                [sys.executable, SCRIPT, src, "-o", dst],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(p.returncode, 0)
            with open(dst, encoding="utf-8") as f:
                self.assertIn("# Brief", f.read())

    def test_invalid_json_returns_1(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            f.write("{not json")
            path = f.name
        try:
            p = subprocess.run(
                [sys.executable, SCRIPT, path],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(p.returncode, 1)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
