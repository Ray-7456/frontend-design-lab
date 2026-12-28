"""Retrieve a small, traceable shortlist from the bundled design catalog."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

CATALOG = Path(__file__).resolve().parents[1] / "data" / "resources.json"
DEMOS = CATALOG.with_name("interactions.json")
RELATED = {
    "多步结账": ("wizard", "多步流程"),
    "多步表单": ("wizard", "向导式多步流程"),
    "聊天审批": ("chat state coverage", "工具调用界面"),
    "语音光球": ("voice orb",),
    "品牌规范": ("brand guidelines",),
    "界面验收": ("visual qa", "measured ui audit"),
    "移动端": ("手机", "mobile", "响应式"),
    "预约": ("日期", "时间选择", "表单", "calendar"),
    "聊天": ("对话", "chat", "消息"),
    "配色": ("色彩", "颜色", "color"),
    "动效": ("动画", "motion", "animation"),
    "仪表盘": ("dashboard", "可视化", "图表"),
    "排版": ("typography", "字距", "行高"),
}


def search(items, query, stack="", category="", limit=4, demos=None):
    terms = set(re.findall(r"[\w+#.-]+", query.casefold()))
    stack = stack.strip().casefold()
    ranked = []
    for item in items:
        if category and item["category"] != category:
            continue
        title = item["name"].casefold()
        tags = [t.casefold() for t in item["tags"]]
        concepts = " ".join(t.get("term_zh", "") for t in item.get("terms", []))
        text = " ".join([title, *tags, item["category"], item["why_good"], concepts]).casefold()
        demo = (demos or {}).get(item["id"])
        controls = ""
        if demo:
            choices = [v for values in demo["options"].values() for v in values]
            controls = " ".join([demo["title"], *demo["options"], *choices, *demo["sliders"]]).casefold()
        score = 0
        hit = []
        for word in sorted(terms):
            if word == item["id"].casefold() or word == title:
                score += 20
                hit.append(word)
            elif word in text:
                score += 6 if word in tags or word in title else 3
                hit.append(word)
            elif word in controls:
                score += 2
                hit.append(word)
            elif any(alt in text for alt in RELATED.get(word, ())):
                score += 1
                hit.append("≈" + word)
        if terms and not score:
            continue
        explicit = bool(stack and re.search(r"(?<![a-z0-9])" + re.escape(stack) + r"(?![a-z0-9])", text))
        row = {k: item[k] for k in ("id", "name", "category", "url")}
        row.update(matches=hit, why=item["why_good"][:145], license=item.get("license") or "待核实")
        if demo:
            row["interaction"] = demo["title"]
        if stack:
            row["stack_mentioned"] = explicit
        ranked.append((score + 2 * explicit, row))
    ranked.sort(key=lambda pair: -pair[0])
    return [row for _, row in ranked[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Space-separated terms")
    parser.add_argument("--stack", default="", help="Prefer explicit mentions, not a compatibility guarantee")
    parser.add_argument("--category", default="")
    parser.add_argument("--categories", action="store_true")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=4)
    parser.add_argument("--demo", metavar="ID", help="Show options, sliders and a design prompt for one resource")
    args = parser.parse_args()
    demos = json.loads(DEMOS.read_text(encoding="utf-8"))
    items = json.loads(CATALOG.read_text(encoding="utf-8"))
    cats = Counter(row["category"] for row in items)
    if args.demo is not None:
        if args.categories or args.category or args.query or args.stack:
            parser.error("Use --demo ID on its own.")
        item = next((row for row in items if row["id"] == args.demo), None)
        if not item or args.demo not in demos:
            parser.error("Unknown resource ID. Search by keyword first.")
        result = {k: item[k] for k in ("id", "name", "url", "license")}
        result["license"] = item.get("license") or "待核实"
        result.update(demos[args.demo])
    elif args.categories:
        result = cats
    elif args.category and args.category not in cats:
        parser.error("Unknown category. Use --categories.")
    elif not args.category and not re.search(r"\w", args.query):
        parser.error("Provide keywords or --category.")
    else:
        rows = search(items, args.query, args.stack, args.category, args.limit, demos)
        result = {"results": rows}
        if not rows:
            result["hint"] = "无匹配。用空格分隔短词，或以 --categories 查看分类。"
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
