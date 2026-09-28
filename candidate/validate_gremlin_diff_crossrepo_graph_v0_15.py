from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_15.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_15"
assert d["authority"]["canon_allowed"] is False
assert d["metrics"]["exact_closed"]==10
assert d["metrics"]["domain_closed"]==3
assert d["metrics"]["active_unresolved_frontier"]==8
laws={x["id"]:x for x in d["candidate_laws"]}
r=laws["XR.PHASE_REFINEMENT_INFORMATION_CHAIN"]
assert r["closure_class"]=="EXACT_CLOSED"
assert r["active_unresolved_frontier"] is False
assert d["phase_refinement_information"]["controls"]["sum_log_residual_max"]==0.0
assert d["phase_refinement_information"]["controls"]["binary_kappa_residual_max"]==0.0
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
