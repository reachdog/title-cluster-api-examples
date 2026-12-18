"""segment_attribute_distribution (60): how listings split by colour, material, season and use.

Use it to see what is common in a market and what is rare.
Returns a list of dimensions with counts.

    python parameters/segment_attribute_distribution.py "area rug"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "segment_attribute_distribution", __doc__.splitlines()[0],
                       {"type": "product_type", "value": "candle"})
