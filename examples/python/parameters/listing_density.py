"""listing_density (67): how many listings and merchants match a search.

A count of matching words, not of identical products.
Returns one set of counts.

    python parameters/listing_density.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "listing_density", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
