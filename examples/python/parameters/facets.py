"""facets (22): filter values found in the title.

Use them to fill the filters on a category page.
Returns a list of {name, values}.

    python parameters/facets.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "facets", __doc__.splitlines()[0])
