"""keyword_intent_stages (41): where each keyword sits in the buying journey.

A model picks the stage: informational, commercial or transactional.
Returns a list of keyword rows.

    python parameters/keyword_intent_stages.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "keyword_intent_stages", __doc__.splitlines()[0], title=KEYWORD_TITLE)
