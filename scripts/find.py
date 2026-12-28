"""Retrieve a small, traceable shortlist from the bundled design catalog."""
import argparse
from decimal import Decimal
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


def resolve_label(raw, labels):
    """Allow an exact label or a unique short prefix such as 审批."""
    key = raw.strip().casefold()
    candidates = [s for s in labels if key and s.casefold().startswith(key)]
    exact = [s for s in candidates if s.casefold() == key]
    if len(exact or candidates) != 1:
        raise ValueError(f"Unknown or ambiguous {raw!r}. Choose from {', '.join(labels)}")
    return (exact or candidates)[0]


def interaction_plan(demo, settings):
    options, sliders = demo["options"], demo["sliders"]
    selected = {}
    for entry in settings:
        field, sep, raw = entry.partition("=")
        if not sep:
            raise ValueError("Use --set FIELD=VALUE")
        label = resolve_label(field, [*options, *sliders])
        if label in selected:
            raise ValueError(f"Repeated field: {label}")
        if label in options:
            selected[label] = resolve_label(raw, options[label])
            continue
        spec = sliders[label]
        low, high, step, default = (Decimal(str(spec[k])) for k in ("min", "max", "step", "default"))
        number = raw.strip().removesuffix(spec["unit"]).strip()
        if not re.fullmatch(r"[+-]?[0-9]{1,12}(?:\.[0-9]{1,10})?", number):
            raise ValueError(f"Expected a number for {label} ({spec['unit']})")
        value = Decimal(number)
        if not low <= value <= high or (value != default and (value - low) % step):
            raise ValueError(f"{label}: {low}..{high}, step {step}, original default {default}")
        selected[label] = f"{value:f}{spec['unit']}"

    parts = []
    for key, value in selected.items():
        part = f"{key}={value}"
        if key in sliders:
            p = sliders[key]
            if Decimal(str(p["default"])) != Decimal(value.removesuffix(p["unit"])):
                part += f"（原值 {p['default']}{p['unit']}）"
        parts.append(part)
    if demo["id"] == "chatcn" and any(k in sliders for k in selected):
        if any(k in options and not v.startswith("流式") for k, v in selected.items()):
            raise ValueError("流式速度仅影响流式状态，请选择流式或去掉速度参数。")
    checks = [demo["feedback"]]
    if options:
        checks.append("切换选项后核对主体与选中标记；用键盘重复操作，焦点保持可见。")
    if sliders:
        for key, spec in sliders.items():
            lo, hi, step = (Decimal(str(spec[k])) for k in ("min", "max", "step"))
            last = lo + ((hi - lo) // step) * step
            unit = spec["unit"]
            checks.append(f"{key}：对照 {lo}{unit} 与 {last}{unit}，核对读数、实际效果和复位。")
            if (Decimal(str(spec["default"])) - lo) % step:
                checks.append(f"{key}的原始默认值不在步长网格上，用原生滑杆时核对实际取值。")
    checks.append("窄屏下不裁切。开启减少动态效果后，直接显示终态，保留文字和选中标记。")
    text = demo["prompt"]
    if parts:
        text += "\n本次选择优先：" + "；".join(parts) + "。"
    return {"selected": selected, "checks": checks,
            "task_prompt": text + "\n验收要求：" + "".join(checks)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Space-separated terms")
    parser.add_argument("--stack", default="", help="Prefer explicit mentions, not a compatibility guarantee")
    parser.add_argument("--category", default="")
    parser.add_argument("--categories", action="store_true")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=4)
    parser.add_argument("--demo", metavar="ID", help="Show options, sliders and a design prompt for one resource")
    parser.add_argument("--set", action="append", default=[], metavar="FIELD=VALUE",
                        help="Choose a demo option or slider value. Repeat for different controls.")
    args = parser.parse_args()
    if args.set and args.demo is None:
        parser.error("--set requires --demo ID")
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
        try:
            result.update(interaction_plan(result, args.set))
        except ValueError as error:
            parser.error(str(error))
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
