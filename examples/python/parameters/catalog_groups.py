"""catalog_groups (54): ways to group your catalog.

Use the groups as ideas for collections. Ask for group_members too if you need the products.
Returns a list of groups.

    python parameters/catalog_groups.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_groups", __doc__.splitlines()[0])
