"""compatibility (25): what the title says the product works with.

Often empty. Check the maker's fit details before you promise a match.
Returns a list of strings.

    python parameters/compatibility.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "compatibility", __doc__.splitlines()[0],
                    title="HEPA Filter for Robot Vacuum 3 Pack")
