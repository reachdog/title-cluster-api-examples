"""intent_dimension_profile (64): the top product clusters, questions and keywords in a category.

Question rows can repeat one shared volume. Check figures with search_volume.
Returns one profile.

    python parameters/intent_dimension_profile.py "scented candles"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "intent_dimension_profile", __doc__.splitlines()[0],
                       {"type": "category", "value": "area rugs"})
