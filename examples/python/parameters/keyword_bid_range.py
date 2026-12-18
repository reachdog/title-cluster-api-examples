"""keyword_bid_range (42): the low and high top-of-page bid for each keyword.

Use it to set a first bid.
Returns a list of keyword rows.

    python parameters/keyword_bid_range.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "keyword_bid_range", __doc__.splitlines()[0])
