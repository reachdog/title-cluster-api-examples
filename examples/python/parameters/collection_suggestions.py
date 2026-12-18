"""collection_suggestions (21): store collections the product could join.

Each one comes with the rule that decides what belongs in it.
Returns a list of {name, criteria, basis}.

    python parameters/collection_suggestions.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "collection_suggestions", __doc__.splitlines()[0])
