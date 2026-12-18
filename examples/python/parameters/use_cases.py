"""use_cases (6): what shoppers use the product for.

A model writes these from the title. Use them as ideas for product page copy.
Returns a list of strings.

    python parameters/use_cases.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "use_cases", __doc__.splitlines()[0])
