"""geographic_demand (34): searches for a product in one country.

Needs a country code. It measures searches in English only.
Returns a list with volume by month.

    python parameters/geographic_demand.py "area rug" --market US
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "geographic_demand", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "scented candle"}, market="GB")
