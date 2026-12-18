"""catalog_content_ideas: content ideas for your catalog.

Ideas are sorted by category.
Returns one set of ideas.

    python parameters/catalog_content_ideas.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_content_ideas", __doc__.splitlines()[0])
