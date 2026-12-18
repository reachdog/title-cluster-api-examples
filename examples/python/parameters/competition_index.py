"""competition_index (43): paid search competition from 0 to 100.

A finer scale than LOW, MEDIUM and HIGH.
Returns a list of keyword rows.

    python parameters/competition_index.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "competition_index", __doc__.splitlines()[0])
