"""category_paths (19): breadcrumbs that lead to the product.

Each path starts from a way people shop, such as an occasion, and ends at a category.
Returns a list of paths.

    python parameters/category_paths.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "category_paths", __doc__.splitlines()[0])
