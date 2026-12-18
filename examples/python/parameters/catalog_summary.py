"""catalog_summary (52): a profile of your catalog.

Shows your top categories, occasions, audiences and seasons.
Returns one profile.

    python parameters/catalog_summary.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_summary", __doc__.splitlines()[0])
