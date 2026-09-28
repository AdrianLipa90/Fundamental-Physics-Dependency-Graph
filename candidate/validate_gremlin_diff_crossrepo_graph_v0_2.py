from __future__ import annotations
import json, re
from pathlib import Path

p=Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_2.json")
d=json.loads(p.read_text())

assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_2"
assert d["status"]=="NON_FEDERATED_CANDIDATE_ONLY"
assert d["authority"]=={
    "canon_allowed": False,
    "candidate_edges_propagate_invalidation": False,
    "main_mutation": False,
}
assert d["gremlin_live"]["tether_status"]=="ACTIVE"
assert d["gremlin_live"]["second_pass_route_species"]==["OWL","SPIDER","HOUND"]

sources={x["id"]:x for x in d["sources"]}
laws={x["id"]:x for x in d["candidate_laws"]}
assert len(sources)==len(d["sources"])
assert len(laws)==len(d["candidate_laws"])

for s in sources.values():
    assert re.fullmatch(r"[0-9a-f]{40}",s["commit"]),s["id"]

required_laws={
    "XR.JOINT_SUPPORT_FIREWALL",
    "XR.IDENTIFIABILITY_RANK_GATE",
    "XR.ONE_WAY_ADAPTER_GATE",
    "XR.REPRESENTATION_PHYSICAL_SPLIT",
    "XR.FROZEN_SOURCE_NULL_GATE",
    "XR.TYPED_SIDECAR_NO_FLATTEN",
    "XR.CURVATURE_PHYSICALIZATION_GATE",
    "XR.LEGACY_TOPOLOGY_PRUNE",
}
assert required_laws <= set(laws)

for law in laws.values():
    assert law["status"].startswith("CANDIDATE_")
    assert len(law["exact_source_scope"])>=2
    assert set(law["exact_source_scope"]) <= set(sources)

node_ids=set(sources)|set(laws)
for e in d["edges"]:
    assert e["from"] in node_ids and e["to"] in node_ids,e
    assert e["promotion"]=="CANDIDATE_ONLY",e

archive_ids={
 "NOEMA.SYSTEM_INDEX_ARCHIVE","NOEMA.MEMORY_LANES_ARCHIVE","NOEMA.ORBITAL_MEMORY_ARCHIVE"
}
for aid in archive_ids:
    assert sources[aid]["fact"].upper().find("ARCHIV")>=0

print(json.dumps({
 "status":"PASS",
 "sources":len(sources),
 "candidate_laws":len(laws),
 "edges":len(d["edges"]),
 "canon_allowed":False,
 "second_pass_live_route":d["gremlin_live"]["second_pass_route_species"],
},sort_keys=True))
