"""buyer_journey_questions (47): questions shoppers ask at each buying stage.

The stages are discovery, evaluation and friction.
Returns questions by stage.

    python parameters/buyer_journey_questions.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "buyer_journey_questions", __doc__.splitlines()[0], ["blog"])
