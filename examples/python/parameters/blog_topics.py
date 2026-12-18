"""blog_topics (38): blog article ideas.

Needs the blog channel.
Returns topics with an angle.

    python parameters/blog_topics.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import content_parameter

if __name__ == "__main__":
    content_parameter(__file__, "blog_topics", __doc__.splitlines()[0], ["blog"])
