"""comparable_listings (68): stored listings of the same product type.

Examples seen when collected, not live stock. The sample file hides the stores and their titles.
Returns a list of listings.

    python parameters/comparable_listings.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "comparable_listings", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
