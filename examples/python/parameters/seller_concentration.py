"""seller_concentration (62): products per merchant and the share held by the top brands.

These are shares of products, not of sales.
Returns one set of figures, or null.

    python parameters/seller_concentration.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "seller_concentration", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
