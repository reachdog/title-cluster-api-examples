"""intent_phrases (13): phrases for what a shopper is trying to do.

These are written suggestions, not measured searches.
Returns a list of {text, basis}.

    python parameters/intent_phrases.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "intent_phrases", __doc__.splitlines()[0])
