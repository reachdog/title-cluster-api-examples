"""catalog_ghost_opportunities: products that may be missing searches.

A model writes the suggested page title and description. Review them.
Returns one set of products.

    python parameters/catalog_ghost_opportunities.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_ghost_opportunities", __doc__.splitlines()[0])
