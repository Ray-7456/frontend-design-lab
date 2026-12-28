import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT if (ROOT / "SKILL.md").is_file() else ROOT / "skills/frontend-design-lab-dsh"


def query(*args):
    return subprocess.run([sys.executable, "-X", "utf8", UI / "scripts/find.py", *args],
                          capture_output=True, encoding="utf-8")


class Interactions(unittest.TestCase):
    def test_controls_and_feedback(self):
        import runpy
        plan = runpy.run_path(str(UI / "scripts/find.py"))["interaction_plan"]
        demos = json.loads((UI / "data/interactions.json").read_text(encoding="utf-8"))
        for uid, demo in demos.items():
            demo["id"] = uid
            with self.subTest(uid=uid):
                self.assertTrue(demo["feedback"])
                self.assertEqual(plan(demo, [])["selected"], {})
                for label, values in demo["options"].items():
                    for value in values:
                        result = plan(demo, [f"{label}={value}"])
                        self.assertEqual(result["selected"][label], value)
                        self.assertIn(value, result["task_prompt"])
                for label, spec in demo["sliders"].items():
                    for value in (spec["min"], spec["default"]):
                        result = plan(demo, [f"{label}={value}"])
                        self.assertIn(label, result["selected"])
                    with self.assertRaises(ValueError):
                        plan(demo, [f"{label}={spec['max'] + 1}"])

    def test_bad_selections(self):
        for entry in ("流式速度=43ms", "流式速度=NaN", "聊天状态=未知", "流式速度=55px", "无效"):
            self.assertNotEqual(query("--demo", "chatcn", "--set", entry).returncode, 0)
        self.assertNotEqual(query("--demo", "chatcn", "--set", "聊天状态=审批",
                                  "--set", "流式速度=60").returncode, 0)
        self.assertNotEqual(query("--demo", "createui", "--set", "密度=紧凑",
                                  "--set", "密度=默认").returncode, 0)

    def test_prompt(self):
        result = json.loads(query("--demo", "chatcn", "--set", "聊天状态=流式",
                                  "--set", "流式速度=60ms").stdout)
        self.assertIn("60ms", result["task_prompt"])
        self.assertIn("40ms", result["task_prompt"])
        self.assertIn(result["feedback"], result["checks"])
        detail = json.loads(query("--demo", "animatix").stdout)
        self.assertIn("680ms/块", detail["task_prompt"])

    def test_coverage(self):
        resources = json.loads((UI / "data/resources.json").read_text(encoding="utf-8"))
        demos = json.loads((UI / "data/interactions.json").read_text(encoding="utf-8"))
        self.assertEqual({r["id"] for r in resources}, set(demos))
        self.assertEqual(len({v["pattern"] for v in demos.values() if "pattern" in v}), 59)
        self.assertEqual(sum(d["type"] == "custom" for d in demos.values()), 54)
        links = [v["fragment"] for v in demos.values() if not v.get("adapted")]
        self.assertEqual(len(set(links)), len(demos) - 5)
        for demo in demos.values():
            self.assertTrue(demo["title"] and demo["prompt"])
            self.assertTrue(demo["options"] or demo["sliders"])
            for param in demo["sliders"].values():
                self.assertGreater(param["step"], 0)
                self.assertLessEqual(param["min"], param["default"])
                self.assertLessEqual(param["default"], param["max"])

    def test_search_then_inspect(self):
        first = json.loads(query("聊天审批", "--limit", "1").stdout)["results"][0]
        self.assertEqual(first["id"], "chatcn")
        detail = json.loads(query("--demo", first["id"]).stdout)
        self.assertEqual(detail["title"], first["interaction"])
        self.assertIn("审批 Approval", detail["options"]["聊天状态 Chat state"])
        self.assertEqual(detail["sliders"]["流式速度（每字间隔）"]["default"], 40)
        self.assertNotEqual(query("--demo", "unknown-id").returncode, 0)

    def test_shared_sources(self):
        by_id = lambda key: json.loads(query("--demo", key).stdout)
        contrast = by_id("contrast-color-baseline-2026-04")
        self.assertEqual(contrast["pattern"], "contrast")
        self.assertNotIn("fragment", contrast)
        self.assertNotEqual(by_id("anthropic-theme-factory")["title"],
                            by_id("anthropic-webapp-testing")["title"])


if __name__ == "__main__":
    unittest.main()
