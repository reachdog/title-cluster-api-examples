"""dimension_cooccurrence (65): the occasions, seasons, uses and audiences linked to a category.

Use it to choose themes for a campaign.
Returns a list of linked values.

    python parameters/dimension_cooccurrence.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "dimension_cooccurrence", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
