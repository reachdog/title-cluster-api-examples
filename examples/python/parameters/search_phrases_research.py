"""search_phrases (16): keywords shoppers search in a market.

A model drops rows that do not fit. It never adds one or changes a figure.
Returns a list of keywords, with how many were reviewed.

    python parameters/search_phrases_research.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "search_phrases", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
