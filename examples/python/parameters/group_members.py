"""group_members (55): the products in each group.

Ask for catalog_groups in the same run to get the group names.
Returns a list of groups with product ids.

    python parameters/group_members.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "group_members", __doc__.splitlines()[0])
