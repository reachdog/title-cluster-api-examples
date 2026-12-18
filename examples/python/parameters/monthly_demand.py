"""monthly_demand (33): searches for each keyword, month by month.

Each keyword also lists its peak months.
Returns a list of keyword rows.

    python parameters/monthly_demand.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "monthly_demand", __doc__.splitlines()[0])
