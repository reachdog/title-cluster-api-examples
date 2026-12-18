"""brand (3): the brand named in the title.

Null means the title names no brand.
Returns text, or null.

    python parameters/brand.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "brand", __doc__.splitlines()[0],
                    title="Hearth and Wick Soy Wax Candle Cedar and Smoke 8 oz")
