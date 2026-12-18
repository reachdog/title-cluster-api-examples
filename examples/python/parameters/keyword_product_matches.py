"""keyword_product_matches (45): which keywords share words with your product.

Needs your own product id, which comes back with each match.
Returns a list of {keyword_id, product_ids, basis}.

    python parameters/keyword_product_matches.py "Beeswax Taper Candles Set of 4 Natural" --client-product-id my-sku-1
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "keyword_product_matches", __doc__.splitlines()[0],
                    title=KEYWORD_TITLE, client_product_id="product-1")
