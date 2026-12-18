"""content_drafts (50): draft copy.

Check every claim before you publish it.
Returns one draft for each channel.

    python parameters/content_drafts.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "content_drafts", __doc__.splitlines()[0], ["blog"])
