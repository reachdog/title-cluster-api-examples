"""attributes (4): the facts the title states, as names and values.

Only facts in the title are returned. Nothing is guessed.
Returns a list of {name, value}.

    python parameters/attributes.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "attributes", __doc__.splitlines()[0])
