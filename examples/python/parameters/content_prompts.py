"""content_prompts (40): writing prompts you can paste into an AI model.

You get one for each channel.
Returns prompts.

    python parameters/content_prompts.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "content_prompts", __doc__.splitlines()[0], ["blog"])
