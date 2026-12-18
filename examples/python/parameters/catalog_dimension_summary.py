"""catalog_dimension_summary (53): every attribute across your catalog, with product counts.

Each row includes a subject you can send to market research.
Returns a list of attributes.

    python parameters/catalog_dimension_summary.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_dimension_summary", __doc__.splitlines()[0])
