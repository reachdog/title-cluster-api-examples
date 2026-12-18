"""alternative_product_types (24): products a shopper might choose instead.

A model writes these. Use them for comparison pages.
Returns a list of strings.

    python parameters/alternative_product_types.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "alternative_product_types", __doc__.splitlines()[0])
