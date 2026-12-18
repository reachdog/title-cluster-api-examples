"""product_type (2): what the product is, as a short phrase.

Use it to sort a messy feed into product types.
Returns text, or null.

    python parameters/product_type.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "product_type", __doc__.splitlines()[0])
