"""variant_dimensions (26): the ways the product could come in different versions.

These are likely choices, such as size or colour, not your real variants.
Returns a list of {name, values, basis}.

    python parameters/variant_dimensions.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "variant_dimensions", __doc__.splitlines()[0])
