"""weekly_market_presence (66): how many products a category holds, week by week.

This is supply over time, not search demand.
Returns a list of weekly counts.

    python parameters/weekly_market_presence.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "weekly_market_presence", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
