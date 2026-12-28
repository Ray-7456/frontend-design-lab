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
