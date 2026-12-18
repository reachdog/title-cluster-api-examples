"""paid_search_competition (31): how contested each keyword is in paid search.

The level is LOW, MEDIUM or HIGH.
Returns a list of keyword rows.

    python parameters/paid_search_competition.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "paid_search_competition", __doc__.splitlines()[0])
