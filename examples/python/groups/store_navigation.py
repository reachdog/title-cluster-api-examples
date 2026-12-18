"""Store navigation: decide where a product lives in your store and how people reach it.

Returns breadcrumbs, categories, filters, collections and search synonyms for one
product, as a CSV with one row per suggestion.

    python groups/store_navigation.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "categories", "category_paths", "facets",
    "collection_suggestions", "synonyms", "taxonomy_mappings",
]


def to_rows(answer: dict) -> list:
    found = [("store category", c["label"], "best fit in Reach Dog data") for c in answer["taxonomy_mappings"] or []]
    found += [("category", name, "") for name in answer["categories"] or []]
    found += [("breadcrumb", " > ".join(p["labels"]), f"{p['co_count']} product clusters share both labels")
              for p in answer["category_paths"] or []]
    found += [("filter", f["name"], ", ".join(f["values"])) for f in answer["facets"] or []]
    found += [("collection", c["name"], c["criteria"]) for c in answer["collection_suggestions"] or []]
    found += [("search synonym", word, "") for word in answer["synonyms"] or []]
    return [{"use_as": use, "value": value, "detail": detail} for use, value, detail in found]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("store-navigation.csv"))
    args, run = parser.parse_args(), Run()
    finish_group(args, __file__, run, to_rows(run.title(args.title, PARAMETERS)))


if __name__ == "__main__":
    main()
