from __future__ import annotations
import json,re
from pathlib import Path

p=Path(__file__).with_name("FPDG_JOINT_DEPENDENCY_LAYER_V0_1.json")
g=json.loads(p.read_text())

assert g["schema"]=="FPDG_JOINT_DEPENDENCY_LAYER_V0_1"
assert g["status"]=="NON_FEDERATED_CANDIDATE_ONLY"
assert g["authority"]["canon_allowed"] is False
assert g["authority"]["main_mutation"] is False
assert g["authority"]["promoted_graph_semantics_unchanged"] is True

rows=g["joint_dependencies"]
assert len(rows)>=5
ids=[r["joint_id"] for r in rows]
assert len(ids)==len(set(ids))
for r in rows:
    assert r["semantics"].startswith("ALL_OF")
    assert len(r["members"])>=2
    assert r["witness"]
    assert r["promotion"]=="CANDIDATE_ONLY_SCHEMA_EXAMPLE"
    c=r["source"].get("commit")
    if c is not None:
        assert re.fullmatch(r"[0-9a-f]{40}",c)

req=set(g["compilation_candidate"]["requirements"])
assert "target cannot be marked satisfied by one incoming member alone" in req
assert g["gremlin_adversarial_review"]["route_species"]==["OWL","RAVEN","SPIDER","HOUND"]
print(json.dumps({"status":"PASS","joint_dependencies":len(rows),"canon_allowed":False},sort_keys=True))
