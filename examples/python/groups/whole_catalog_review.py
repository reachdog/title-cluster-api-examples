"""Whole catalog review: all 11 catalog outputs for a store, in one run.

Sends up to 500 titles, shows the quote, then saves the full result as JSON and
prints the main points.

    python groups/whole_catalog_review.py --csv my-catalog.csv
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import (Run, add_catalog_options, arguments, confirm_quote, read_titles,
                      save_sample)

OUTPUTS = [
    "catalog_summary", "catalog_dimension_summary", "catalog_groups", "group_members",
    "ungrouped_items", "catalog_products", "catalog_briefing", "catalog_questions",
    "catalog_ghost_opportunities", "catalog_keyword_opportunities", "catalog_content_ideas",
]


def main_points(answer: dict) -> list:
    summary = answer["catalog_summary"]
    keywords = answer["catalog_keyword_opportunities"]
    return [
        f"Products matched: {summary['products_matched']} of {summary['products_found']}",
        f"Season tag on most products: {summary['seasonal_peak'] or 'none'}",
        f"Attributes found: {len(answer['catalog_dimension_summary'])}",
        f"Groups: {', '.join(g['label'] + ' (' + str(g['count']) + ')' for g in answer['catalog_groups']) or 'none'}",
        f"Products in no group: {len(answer['ungrouped_items'])}",
        f"Keywords found: {len(keywords['keyword_all'])}, low competition: {keywords['low_competition_count']}",
        f"Products that may be missing searches: {answer['catalog_ghost_opportunities']['ghost_count']}",
        f"Content ideas: {answer['catalog_content_ideas']['content_ideas_count']}",
    ]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    add_catalog_options(parser)
    parser.add_argument("--out", type=Path, default=Path("whole-catalog-review.json"))
    args, run = parser.parse_args(), Run()
    answer = run.catalog(read_titles(args.csv)[:500], OUTPUTS, confirm_quote(args))
    args.out.write_text(json.dumps(answer, indent=2, ensure_ascii=False), encoding="utf-8")
    points = main_points(answer)
    print("\n".join(points))
    print(f"\nWrote {args.out}")
    if args.save_sample:
        save_sample("groups", Path(__file__).stem, run.calls, points)


if __name__ == "__main__":
    main()
