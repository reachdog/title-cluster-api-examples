"""Market entry check: how big and how crowded a market is before you launch.

Reads the title first, then researches the market for its product type and
writes one row per finding. Counts cover the stores Reach Dog tracks. They are
not sales figures.

    python groups/market_entry_check.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "market_coverage", "brand_presence", "seller_concentration", "segment_attribute_distribution",
    "listing_density", "comparable_listings", "demand_supply_opportunities",
]


def percent(share) -> str:
    return "" if share is None else f"{share:.1%}"


def to_rows(product_type: str, answer: dict) -> list:
    size = answer["market_coverage"] or {}
    makeup = answer["seller_concentration"] or {}
    density = answer["listing_density"] or {}
    found = [
        ("product type", product_type, ""),
        ("products in the market", size.get("products"), ""),
        ("merchants", size.get("merchants"), ""),
        ("brands", size.get("brands"), ""),
        ("products per merchant", makeup.get("products_per_merchant"), ""),
        ("share held by the top 5 brands", percent(makeup.get("top_5_brand_product_share")), "share of products"),
        ("listings that match the words", density.get("observed_listings"),
         "at least this many" if density.get("capped") else ""),
        ("comparable listings found", len(answer["comparable_listings"] or []), ""),
    ]
    found += [("top brand", b["name"], f"{percent(b['product_share'])} of products")
              for b in (answer["brand_presence"] or [])[:5]]
    for part in answer["segment_attribute_distribution"] or []:
        common = ", ".join(f"{v['value']} ({v['count']})" for v in part["values"][:3])
        if common:
            found.append((f"most common {part['dimension']}", common, "number of listings"))
    items = (answer["demand_supply_opportunities"] or {}).get("items") or []
    found += [("searched, few listings", i["keyword"],
               f"{i['search_volume']} searches a month, {i['supply']['observed_listings']} listings")
              for i in items[:5]]
    return [{"finding": name, "value": value, "detail": detail} for name, value, detail in found]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("market-entry-check.csv"))
    args, run = parser.parse_args(), Run()
    product_type = run.title(args.title, ["product_type"])["product_type"]
    answer = run.research({"type": "title_result", "id": run.result_id}, PARAMETERS)
    finish_group(args, __file__, run, to_rows(product_type, answer))


if __name__ == "__main__":
    main()
