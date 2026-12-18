"""Cross-sell and bundles: what to show next to a product.

Splits the suggestions into add-ons, alternatives and things the product works
with. A model writes the first two, so treat them as ideas, not purchase data.

    python groups/cross_sell.py "Ultrasonic Essential Oil Diffuser Wood Grain 300 ml"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import DEMO_TITLE, Run, arguments, finish_group

PARAMETERS = [
    "related_product_types", "alternative_product_types", "compatibility",
]


PLACEMENTS = {
    "related_product_types": "offer as an add-on",
    "alternative_product_types": "show in a comparison",
    "compatibility": "works with, as stated in the title",
}


def to_rows(answer: dict) -> list:
    return [{"placement": placement, "product": product}
            for name, placement in PLACEMENTS.items() for product in answer[name] or []]


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("cross-sell.csv"))
    args, run = parser.parse_args(), Run()
    finish_group(args, __file__, run, to_rows(run.title(args.title, PARAMETERS)))


if __name__ == "__main__":
    main()
