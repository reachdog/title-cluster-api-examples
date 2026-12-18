"""catalog_questions: questions worth asking about your catalog.

Built from your catalog's own tags.
Returns one set of questions.

    python parameters/catalog_questions.py --csv my-catalog.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import catalog_parameter

if __name__ == "__main__":
    catalog_parameter(__file__, "catalog_questions", __doc__.splitlines()[0])
