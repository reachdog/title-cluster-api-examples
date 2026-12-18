"""audiences (8): who the product is for.

A model writes these from the title. Use them to plan campaigns.
Returns a list of strings.

    python parameters/audiences.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "audiences", __doc__.splitlines()[0])
