"""related_product_types (23): products shoppers often need with this one.

A model writes these. They are not purchase data.
Returns a list of strings.

    python parameters/related_product_types.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "related_product_types", __doc__.splitlines()[0])
