"""cluster_ids (18): ids of related product clusters.

Related products, not exact matches. Look one up with GET /v1/clusters/{id}.
Returns a list of ids.

    python parameters/cluster_ids.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import title_parameter

if __name__ == "__main__":
    title_parameter(__file__, "cluster_ids", __doc__.splitlines()[0])
