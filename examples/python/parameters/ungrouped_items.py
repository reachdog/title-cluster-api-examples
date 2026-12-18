"""ungrouped_items (56): products that fit no group.

These often need a clearer title.
Returns a list of products.

    python parameters/ungrouped_items.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "ungrouped_items", __doc__.splitlines()[0])
