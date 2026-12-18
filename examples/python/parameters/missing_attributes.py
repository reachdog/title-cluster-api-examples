"""missing_attributes (27): facts a shopper would want that the title leaves out.

Use it to find listings that need more detail before you send them to a
marketplace or write a product page. Returns a list of strings.

    python parameters/missing_attributes.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import run_title_parameter

if __name__ == "__main__":
    run_title_parameter("missing_attributes", __doc__.splitlines()[0])
