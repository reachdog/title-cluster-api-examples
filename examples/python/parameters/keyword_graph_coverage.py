"""keyword_graph_coverage (44): whether each keyword is linked to a product cluster.

A linked keyword has products behind it in Reach Dog data.
Returns a list of keyword rows.

    python parameters/keyword_graph_coverage.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "keyword_graph_coverage", __doc__.splitlines()[0], title=KEYWORD_TITLE)
