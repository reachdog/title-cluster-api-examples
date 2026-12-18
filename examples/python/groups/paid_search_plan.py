"""Paid search plan: keywords for a product with volume, cost and competition side by side.

Joins five measurements by keyword id and writes a CSV, most searched first.
An empty cell means no measurement was available. Check each keyword fits your
product before you bid on it.

    python groups/paid_search_plan.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "search_volume", "cpc", "keyword_bid_range",
    "paid_search_competition", "competition_index",
]


def money(amount):
    return None if amount is None else round(amount, 2)


def to_rows(answer: dict) -> list:
    keywords = {}
    for name in PARAMETERS:
        for row in answer[name] or []:
            keywords.setdefault(row["id"], {"keyword": row["text"]})[name] = row[name]
    rows = []
    for found in keywords.values():
        bids = found.get("keyword_bid_range") or {}
        rows.append({
            "keyword": found["keyword"],
            "monthly_searches": found.get("search_volume"),
            "cost_per_click": money(found.get("cpc")),
            "low_bid": money(bids.get("low")),
            "high_bid": money(bids.get("high")),
            "competition": found.get("paid_search_competition"),
            "competition_index": found.get("competition_index"),
        })
    return sorted(rows, key=lambda row: row["monthly_searches"] or 0, reverse=True)


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("paid-search-plan.csv"))
    args, run = parser.parse_args(), Run()
    finish_group(args, __file__, run, to_rows(run.title(args.title, PARAMETERS)))


if __name__ == "__main__":
    main()
