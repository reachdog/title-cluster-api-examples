"""search_phrases (16): keywords shoppers search for the product.

Chosen from stored keyword data.
Returns a list of keyword rows.

    python parameters/search_phrases.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "search_phrases", __doc__.splitlines()[0], title=KEYWORD_TITLE)
