"""first_test (51): one simple test to run first.

It names where to run the test and what to measure. You do the measuring.
Returns one test for each channel.

    python parameters/first_test.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "first_test", __doc__.splitlines()[0], ["blog"])
