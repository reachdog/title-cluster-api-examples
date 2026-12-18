"""occasions (7): events and occasions the product suits.

A model writes these from the title. Use them to plan gift guides and seasonal pages.
Returns a list of strings.

    python parameters/occasions.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "occasions", __doc__.splitlines()[0])
