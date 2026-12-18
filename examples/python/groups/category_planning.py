"""Category planning: what shoppers want from a category and which stores sell it.

Returns the top searches, the occasions, seasons and audiences linked to the
category, and the mix of stores that sell it.

    python groups/category_planning.py "scented candles"
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import Run, arguments, finish_group

PARAMETERS = ["intent_dimension_profile", "dimension_cooccurrence", "merchant_type_assortment"]


def to_rows(answer: dict) -> list:
    profile = answer["intent_dimension_profile"] or {}
    stores = (answer["merchant_type_assortment"] or {}).get("sample") or []
    # Keywords phrased as questions can carry a volume shared with others, so they are left out here.
    searches = [k for k in profile.get("top_keywords") or [] if not k["text"].endswith("?")]
    found = [("top search", k["text"], k["search_volume"], "searches a month") for k in searches[:10]]
    found += [("shopper question", q, "", "") for q in (profile.get("top_questions") or [])[:5]]
    found += [(f"linked {link['dimension']}", link["value"], link["shared_clusters"], "shared product clusters")
              for link in (answer["dimension_cooccurrence"] or [])[:15]]
    kinds = Counter(store["merchant_type"] or "not classified" for store in stores)
    found += [("store type", kind, count, f"of {len(stores)} stores sampled") for kind, count in kinds.most_common()]
    return [{"finding": a, "value": b, "amount": c, "unit": d} for a, b, c, d in found]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("category", nargs="?", default="area rugs")
    parser.add_argument("--out", type=Path, default=Path("category-planning.csv"))
    args, run = parser.parse_args(), Run()
    answer = run.research({"type": "category", "value": args.category}, PARAMETERS)
    finish_group(args, __file__, run, to_rows(answer))


if __name__ == "__main__":
    main()
