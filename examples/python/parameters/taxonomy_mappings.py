"""taxonomy_mappings (20): the Reach Dog category that fits the product best.

At most one category comes back, with the buyers and occasions linked to it.
Returns a list with at most one category.

    python parameters/taxonomy_mappings.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "taxonomy_mappings", __doc__.splitlines()[0])
