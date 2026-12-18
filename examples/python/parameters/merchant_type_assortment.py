"""merchant_type_assortment (63): a sample of stores in a category and what kind they are.

The sample file hides the store names. Your own run shows them.
Returns a sample of stores.

    python parameters/merchant_type_assortment.py "area rugs"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "merchant_type_assortment", __doc__.splitlines()[0],
                       {"type": "category", "value": "home fragrance"})
