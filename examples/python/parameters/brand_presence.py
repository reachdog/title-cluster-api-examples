"""brand_presence (61): the brands in a market and their share of listings.

The share is of products, not of sales.
Returns a list of brands.

    python parameters/brand_presence.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "brand_presence", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
