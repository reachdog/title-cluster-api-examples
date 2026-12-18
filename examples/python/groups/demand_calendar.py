"""Demand calendar: when shoppers search for a product, and how crowded its category is.

Asks for monthly searches and the recent trend, finds the product's Reach Dog
category, then looks up how many products that category held each week.

    python groups/demand_calendar.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

TITLE_PARAMETERS = ["monthly_demand", "demand_trend", "taxonomy_mappings"]


def keyword_rows(answer: dict) -> list:
    trends = {row["id"]: row["demand_trend"] or {} for row in answer["demand_trend"] or []}
    rows = []
    for row in answer["monthly_demand"] or []:
        history = row["monthly_demand"] or {}
        points = history.get("points") or []
        if not points:
            continue
        top = max(points, key=lambda point: point["volume"] or 0)
        trend = trends.get(row["id"], {})
        rows.append({
            "subject": row["text"],
            "measure": "searches",
            "busiest_month": f"{top['year']}-{top['month']:02d}",
            "amount_then": top["volume"],
            "recent_change_percent": trend.get("change_percent"),
        })
    return sorted(rows, key=lambda row: row["amount_then"] or 0, reverse=True)


def category_row(category: str, presence: dict) -> list:
    points = (presence or {}).get("points") or []
    if not points:
        return []
    first, last = points[0], points[-1]
    top = max(points, key=lambda point: point["product_count"])
    change = round(100 * (last["product_count"] / first["product_count"] - 1), 1) if first["product_count"] else None
    return [{"subject": category, "measure": f"products listed, {first['week']} to {last['week']}",
             "busiest_month": top["week"][:7], "amount_then": top["product_count"], "recent_change_percent": change}]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("demand-calendar.csv"))
    args, run = parser.parse_args(), Run()
    answer = run.title(args.title, TITLE_PARAMETERS)
    rows = keyword_rows(answer)
    for mapping in answer["taxonomy_mappings"] or []:
        category = mapping["label"]
        found = run.research({"type": "category", "value": category}, ["weekly_market_presence"])
        rows += category_row(category, found["weekly_market_presence"])
    finish_group(args, __file__, run, rows)


if __name__ == "__main__":
    main()
