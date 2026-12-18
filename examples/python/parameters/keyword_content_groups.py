"""keyword_content_groups (46): keywords sorted into content themes.

The title request must include a keyword field, so this script asks for search_phrases.
Returns themes with keyword ids.

    python parameters/keyword_content_groups.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "keyword_content_groups", __doc__.splitlines()[0], ["blog"],
                      needs="search_phrases", title=KEYWORD_TITLE)
