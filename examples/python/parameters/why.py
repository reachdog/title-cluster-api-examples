"""why (11): reasons shoppers want the product.

A model writes these from the title. Use them as starting points for benefit copy.
Returns a list of strings.

    python parameters/why.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "why", __doc__.splitlines()[0])
