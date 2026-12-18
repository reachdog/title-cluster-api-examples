"""content_brief (49): a brief with the objective, audience and key points.

It also lists facts you should add before you publish.
Returns one brief for each channel.

    python parameters/content_brief.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "content_brief", __doc__.splitlines()[0], ["blog"])
