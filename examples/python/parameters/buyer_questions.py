"""buyer_questions (15): questions shoppers ask about this kind of product.

These are modeled phrasings, not search logs. The volume belongs to the parent keyword.
Returns a list of questions.

    python parameters/buyer_questions.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "buyer_questions", __doc__.splitlines()[0], title=KEYWORD_TITLE)
