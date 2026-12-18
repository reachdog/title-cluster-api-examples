"""catalog_products: prepared product records and catalog health.

Use it to find rows that could not be read or matched.
Returns one set of records and checks.

    python parameters/catalog_products.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_products", __doc__.splitlines()[0])
