"""audience_fit (48): who the product suits and what they need.

It also lists facts you should add before you publish.
Returns one fit for each audience.

    python parameters/audience_fit.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "audience_fit", __doc__.splitlines()[0], ["blog"])
