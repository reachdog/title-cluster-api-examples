"""localized_terms (28): suggested wording for another country.

Needs a locale. Have a native speaker review the terms.
Returns a list of {text, basis, locale}.

    python parameters/localized_terms.py "Beeswax Taper Candles Set of 4 Natural" --locale de-DE
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "localized_terms", __doc__.splitlines()[0], locale="en-GB")
