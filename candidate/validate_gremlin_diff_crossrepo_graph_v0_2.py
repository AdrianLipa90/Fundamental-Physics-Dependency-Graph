from __future__ import annotations

import json
import re
from pathlib import Path

p = Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_2.json")
g = json.loads(p.read_text())

assert g["schema"] == "FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_2"
assert g["status"] == "NON_FEDERATED_CANDIDATE_ONLY"
assert g["authority"] == {
    "canon_allowed": False,
    "candidate_edges_propagate_invalidation": False,
    "main_mutation": False,
}
assert g["supersedes"]["immutable"] is True
assert g["gremlin_live_v02"]["tether_status"] == "ACTIVE"
assert g["gremlin_live_v02"]["query_execution_authority"] is False
assert set(g["gremlin_live_v02"]["route_species"]) == {"OWL","SPIDER","HOUND","MOLE"}

sources = g["sources"]
laws = g["candidate_laws"]
edges = g["edges"]
ids = [x["id"] for x in sources] + [x["id"] for x in laws]
assert len(ids) == len(set(ids))

for s in sources:
    assert re.fullmatch(r"[0-9a-f]{40}", s["commit"]), s["id"]
    assert s["repo"].startswith("AdrianLipa90/")

for law in laws:
    assert law["status"].startswith("CANDIDATE_")
    assert law["exact_source_scope"]
    for sid in law["exact_source_scope"]:
        assert sid in {x["id"] for x in sources}

idset = set(ids)
for e in edges:
    assert e["from"] in idset and e["to"] in idset, e
    assert e["promotion"] == "CANDIDATE_ONLY"

m = g["metrics"]
assert m["source_count"] == len(sources) == 22
assert m["candidate_law_count"] == len(laws) == 10
assert m["edge_count"] == len(edges) == 45
assert m["source_repositories"] == len({x["repo"] for x in sources}) == 17

archival = {
    "NOEMA.ARCHIVE_SYSTEM_INDEX",
    "NOEMA.ARCHIVE_MEMORY_LANES",
    "NOEMA.ARCHIVE_ORBITAL_MEMORY",
}
assert archival <= {x["id"] for x in sources}

print(json.dumps({
    "status":"PASS",
    "sources":len(sources),
    "candidate_laws":len(laws),
    "edges":len(edges),
    "source_repositories":m["source_repositories"],
    "canon_allowed":False,
}, sort_keys=True))
