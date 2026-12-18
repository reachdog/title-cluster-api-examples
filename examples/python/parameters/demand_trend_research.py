"""demand_trend (32): the change in searches across a market.

Rows with an empty context have no recorded source. Treat them as unverified.
Returns a list of keyword rows.

    python parameters/demand_trend_research.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "demand_trend", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
