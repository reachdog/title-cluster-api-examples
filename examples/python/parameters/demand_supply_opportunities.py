"""demand_supply_opportunities (36): keywords with demand but few listings.

A higher score means more searches for each listing found.
Returns a list of keywords with scores.

    python parameters/demand_supply_opportunities.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "demand_supply_opportunities", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
