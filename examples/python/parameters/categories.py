"""categories (5): shopping categories the product belongs in.

A model writes these from the title, so review them before you publish.
Returns a list of strings.

    python parameters/categories.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "categories", __doc__.splitlines()[0])
