"""long_tail_keywords (14): longer, more specific keywords for the product.

Chosen from stored keyword data.
Returns a list of keyword rows.

    python parameters/long_tail_keywords.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "long_tail_keywords", __doc__.splitlines()[0], title=KEYWORD_TITLE)
