"""title (1): the title you sent, unchanged.

Use it to keep the original title next to the other fields when you store results.
Returns text.

    python parameters/title.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "title", __doc__.splitlines()[0])
