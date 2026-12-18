"""SEO keyword plan: keywords sorted by buying stage, with questions to answer on the page.

Returns one row per keyword, phrase or question. Keywords come from stored
keyword data. Phrases are written suggestions with no search figures.

    python groups/seo_keyword_plan.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "search_phrases", "long_tail_keywords", "intent_phrases", "buyer_questions",
    "keyword_intent_stages", "keyword_graph_coverage", "keyword_product_matches",
]


def to_rows(answer: dict) -> list:
    stages = {row["id"]: row["keyword_intent_stages"] or {} for row in answer["keyword_intent_stages"] or []}
    linked = {row["id"]: row["keyword_graph_coverage"] for row in answer["keyword_graph_coverage"] or []}
    matched = {row["keyword_id"] for row in answer["keyword_product_matches"] or []}
    long_tail = {row["id"] for row in answer["long_tail_keywords"] or []}
    keywords = {row["id"]: row["text"]
                for name in ("search_phrases", "long_tail_keywords") for row in answer[name] or []}

    rows = [{
        "type": "long-tail keyword" if key in long_tail else "keyword",
        "text": text,
        "stage": stages.get(key, {}).get("stage", ""),
        "shares_words_with_title": "yes" if key in matched else "no",
        "linked_to_products": linked.get(key, ""),
    } for key, text in keywords.items()]
    rows.sort(key=lambda row: (row["shares_words_with_title"] == "no", row["stage"]))
    for kind, name in (("question", "buyer_questions"), ("suggested phrase", "intent_phrases")):
        rows += [{"type": kind, "text": row["text"], "stage": "", "shares_words_with_title": "",
                  "linked_to_products": ""} for row in answer[name] or []]
    return rows


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=KEYWORD_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("seo-keyword-plan.csv"))
    parser.add_argument("--product-id", default="product-1", help="your own id for the product")
    args, run = parser.parse_args(), Run()
    answer = run.title(args.title, PARAMETERS, client_product_id=args.product_id)
    finish_group(args, __file__, run, to_rows(answer))


if __name__ == "__main__":
    main()
