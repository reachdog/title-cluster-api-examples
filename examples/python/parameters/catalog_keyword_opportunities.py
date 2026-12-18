"""catalog_keyword_opportunities: measured keywords for your top categories.

Keywords are screened for relevance to your catalog.
Returns one set of keywords.

    python parameters/catalog_keyword_opportunities.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_keyword_opportunities", __doc__.splitlines()[0])
