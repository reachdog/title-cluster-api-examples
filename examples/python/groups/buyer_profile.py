"""Buyer profile: who buys a product, when, where, what for and why.

Returns one row per question, ready to paste into a campaign or product page brief.

    python groups/buyer_profile.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "audiences", "use_cases", "occasions",
    "seasons", "where", "why",
    "how",
]


QUESTIONS = {
    "audiences": "Who buys it?",
    "use_cases": "What do they use it for?",
    "occasions": "For which occasions?",
    "seasons": "In which seasons?",
    "where": "Where do they use it?",
    "why": "Why do they want it?",
    "how": "How do they use it?",
}


def to_rows(answer: dict) -> list:
    return [{"question": question, "answer": "; ".join(answer[name] or []) or "nothing found"}
            for name, question in QUESTIONS.items()]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("buyer-profile.csv"))
    args, run = parser.parse_args(), Run()
    finish_group(args, __file__, run, to_rows(run.title(args.title, PARAMETERS)))


if __name__ == "__main__":
    main()
