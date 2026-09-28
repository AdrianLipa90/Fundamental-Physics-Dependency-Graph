from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_14.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_14"
assert d["authority"]["canon_allowed"] is False
assert d["metrics"]["exact_closed"]==9
assert d["metrics"]["domain_closed"]==3
assert d["metrics"]["retired"]==1
assert "XR.ACTIVE_TOPOLOGY_PRUNE" in d["retired_laws"]
assert "XR.NESTED_PROJECTOR_CHAIN_CLOSURE" in d["closed_laws"]
assert "XR.FINITE_MODULAR_JOINT_COMPILER" in d["closed_laws"]
assert "XR.REPRESENTATION_PHYSICAL_SPLIT" in d["active_frontier_laws"]
assert "XR.MATCHED_PHASE_ORDER_NULL_GATE" in d["active_frontier_laws"]
assert all("closure_class" in l for l in d["candidate_laws"])
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["graph_policy_v14"]["do_not_reopen_exact_closed_without_counterexample"] is True
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
