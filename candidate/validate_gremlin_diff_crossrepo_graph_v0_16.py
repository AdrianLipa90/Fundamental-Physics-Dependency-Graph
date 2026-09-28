from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_16.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_16"
assert d["authority"]["canon_allowed"] is False
assert d["metrics"]["exact_closed"]==11
assert d["metrics"]["domain_closed"]==3
assert d["metrics"]["active_unresolved_frontier"]==8
laws={x["id"]:x for x in d["candidate_laws"]}
q=laws["XR.FINITE_INFORMATION_CASCADE"]
assert q["closure_class"]=="EXACT_CLOSED"
assert q["active_unresolved_frontier"] is False
assert d["finite_information_cascade"]["inequalities"]==["H2(B)<=H2(W)<=ln L","N_eff(B)<=N_eff(W)<=L"]
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
