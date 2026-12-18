"""Catalog cleanup: turn raw product titles into a to-do list for your catalog team.

For each title it returns what the product is, the brand, the facts the title
states, the facts it leaves out, the options shoppers choose between and the ids
of related product clusters.
The output is a CSV with one row per product, worst listings first.

    python groups/catalog_cleanup.py
    python groups/catalog_cleanup.py --csv my-catalog.csv --limit 20 --out cleanup.csv

The CSV needs a "title" column.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_CATALOG, Run, arguments, read_titles, save_sample, write_csv

PARAMETERS = ["title", "product_type", "brand", "attributes", "variant_dimensions",
              "missing_attributes", "cluster_ids"]


def to_row(answer: dict) -> dict:
    missing = answer["missing_attributes"] or []
    return {
        "title": answer["title"],
        "product_type": answer["product_type"] or "",
        "brand": answer["brand"] or "",
        "stated_facts": "; ".join(f"{a['name']}: {a['value']}" for a in answer["attributes"] or []),
        "choices": "; ".join(v["name"] for v in answer["variant_dimensions"] or []),
        "missing_count": len(missing),
        "missing_facts": "; ".join(missing),
        "related_clusters": "; ".join(answer["cluster_ids"] or []),
    }


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("--csv", type=Path, default=DEMO_CATALOG, help="catalog with a title column")
    parser.add_argument("--limit", type=int, default=3, help="how many titles to send (default 3)")
    parser.add_argument("--out", type=Path, default=Path("catalog-cleanup.csv"))
    args, run = parser.parse_args(), Run()

    rows = []
    for title in read_titles(args.csv)[:args.limit]:
        try:
            rows.append(to_row(run.title(title, PARAMETERS)))
        except RuntimeError as error:
            print(f"Skipped {title!r}: {error}", file=sys.stderr)
    if not rows:
        sys.exit("No title returned a result.")

    rows.sort(key=lambda row: row["missing_count"], reverse=True)
    write_csv(args.out, rows)
    for row in rows:
        print(f"{row['missing_count']} missing  {row['title']}\n           {row['missing_facts']}")
    print(f"\nWrote {args.out}")
    if args.save_sample:
        save_sample("groups", Path(__file__).stem, run.calls, rows)


if __name__ == "__main__":
    main()
