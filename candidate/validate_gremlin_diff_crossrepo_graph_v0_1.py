from __future__ import annotations

import json
import re
from pathlib import Path

p = Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_1.json")
data = json.loads(p.read_text())

assert data["status"] == "NON_FEDERATED_CANDIDATE_ONLY"
assert data["authority"]["canon_allowed"] is False
assert data["authority"]["candidate_edges_propagate_invalidation"] is False
assert data["authority"]["main_mutation"] is False

ids = {s["id"] for s in data["sources"]} | {x["id"] for x in data["candidate_laws"]}
assert len(ids) == len(data["sources"]) + len(data["candidate_laws"])

for source in data["sources"]:
    assert re.fullmatch(r"[0-9a-f]{40}", source["commit"]), source

for law in data["candidate_laws"]:
    assert law["status"].startswith("CANDIDATE_"), law
    assert len(law["exact_source_scope"]) >= 2, law

for edge in data["edges"]:
    assert edge["from"] in ids and edge["to"] in ids, edge
    assert edge["promotion"] == "CANDIDATE_ONLY", edge

print(json.dumps({
    "status": "PASS",
    "sources": len(data["sources"]),
    "candidate_laws": len(data["candidate_laws"]),
    "edges": len(data["edges"]),
    "canon_allowed": False,
}, sort_keys=True))
