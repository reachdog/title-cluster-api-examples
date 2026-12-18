"""demand_trend (32): the change in searches between two periods.

Use it to see which keywords are growing.
Returns a list of keyword rows.

    python parameters/demand_trend.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "demand_trend", __doc__.splitlines()[0])
