"""New country check: local wording for a product and how often people search for it there.

Searches are measured in English only, so they undercount countries where people
shop in another language. Have a native speaker review the wording.

    python groups/new_country_check.py "Beeswax Taper Candles Set of 4 Natural" --locale de-DE --market DE
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group


def to_rows(words: dict, demand: dict) -> list:
    found = [("suggested wording", term["text"], term["locale"]) for term in words["localized_terms"] or []]
    for row in demand["geographic_demand"] or []:
        place = row["geographic_name"]
        found.append((f"searches a month in {place}", row["search_volume"], row["keyword"]))
        found += [(f"searches in {m['year']}-{m['month']:02d}", m["volume"], row["keyword"])
                  for m in row["monthly_demand"] or []]
    return [{"finding": name, "value": value, "detail": detail} for name, value, detail in found]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--locale", default="en-GB", help="language and country, for example de-DE")
    parser.add_argument("--market", default="GB", help="country code, for example DE")
    parser.add_argument("--out", type=Path, default=Path("new-country-check.csv"))
    args, run = parser.parse_args(), Run()
    words = run.title(args.title, ["product_type", "localized_terms"], locale=args.locale)
    # geographic_demand has to be requested on its own.
    demand = run.research({"type": "title_result", "id": run.result_id}, ["geographic_demand"], market=args.market)
    finish_group(args, __file__, run, to_rows(words, demand))


if __name__ == "__main__":
    main()
