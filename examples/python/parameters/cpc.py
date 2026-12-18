"""cpc (29): estimated cost per click for each keyword.

The midpoint between the low and high top-of-page bid.
Returns a list of keyword rows.

    python parameters/cpc.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "cpc", __doc__.splitlines()[0])
