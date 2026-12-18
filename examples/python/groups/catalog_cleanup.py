"""Catalog cleanup: turn raw product titles into a to-do list for your catalog team.

For each title it returns what the product is, the brand, the facts the title
states, the facts it leaves out and the options shoppers choose between.
The output is a CSV with one row per product, worst listings first.

    python groups/catalog_cleanup.py
    python groups/catalog_cleanup.py --csv my-catalog.csv --limit 20 --out cleanup.csv

The CSV needs a "title" column.
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import HERE, match_title, save_sample

PARAMETERS = ["product_type", "brand", "attributes", "variant_dimensions", "missing_attributes"]
DEMO_CATALOG = HERE.parents[1] / "workflows" / "demo" / "demo-catalog-hearth-and-wick.csv"
COLUMNS = ["title", "product_type", "brand", "stated_facts", "choices", "missing_count", "missing_facts"]


def to_row(title: str, answer: dict) -> dict:
    missing = answer["missing_attributes"] or []
    return {
        "title": title,
        "product_type": answer["product_type"] or "",
        "brand": answer["brand"] or "",
        "stated_facts": "; ".join(f"{a['name']}: {a['value']}" for a in answer["attributes"] or []),
        "choices": "; ".join(v["name"] for v in answer["variant_dimensions"] or []),
        "missing_count": len(missing),
        "missing_facts": "; ".join(missing),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", type=Path, default=DEMO_CATALOG, help="catalog with a title column")
    parser.add_argument("--limit", type=int, default=3, help="how many titles to send (default 3)")
    parser.add_argument("--out", type=Path, default=Path("catalog-cleanup.csv"))
    parser.add_argument("--save-sample", action="store_true", help="also write the run to samples/")
    args = parser.parse_args()

    with args.csv.open(encoding="utf-8-sig", newline="") as source:
        titles = [row["title"].strip() for row in csv.DictReader(source) if row["title"].strip()]

    rows, calls = [], []
    for title in titles[:args.limit]:
        request = {"title": title, "parameters": PARAMETERS}
        try:
            answer = match_title(**request)
        except RuntimeError as error:
            print(f"Skipped {title!r}: {error}", file=sys.stderr)
            continue
        rows.append(to_row(title, answer))
        calls.append({"path": "/v1/title-matches", "request": request, "response": answer})
    if not rows:
        sys.exit("No title returned a result.")

    rows.sort(key=lambda row: row["missing_count"], reverse=True)
    with args.out.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(f"{row['missing_count']} missing  {row['title']}\n           {row['missing_facts']}")
    print(f"\nWrote {args.out}")
    if args.save_sample:
        save_sample("groups", "catalog_cleanup", calls, rows)


if __name__ == "__main__":
    main()
