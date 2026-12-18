"""category_paths (19): every shopping path from an occasion, season, use or audience.

Use it to plan navigation around how people shop.
Returns a list of paths, strongest link first.

    python parameters/category_paths_research.py "baby shower" --type dimension --dimension occasion
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import research_parameter

if __name__ == "__main__":
    research_parameter(__file__, "category_paths", __doc__.splitlines()[0],
                       {"type": "dimension", "dimension": "occasion", "value": "gift giving"})
