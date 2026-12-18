"""seasons (9): seasons the product is relevant to.

The list can be empty for products with no season.
Returns a list of strings.

    python parameters/seasons.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "seasons", __doc__.splitlines()[0])
