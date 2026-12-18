"""market_coverage (35): how many products, merchants and brands are in a market.

Counts cover the stores Reach Dog tracks, not sales.
Returns one set of counts, or null.

    python parameters/market_coverage.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "market_coverage", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
