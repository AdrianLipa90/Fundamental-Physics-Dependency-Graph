from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_17.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_17"
assert d["metrics"]["exact_closed"]==13
assert d["metrics"]["domain_closed"]==3
assert d["metrics"]["active_unresolved_frontier"]==8
laws={x["id"]:x for x in d["candidate_laws"]}
assert laws["XR.FINITE_SUBGROUP_PROJECTOR_IDENTIFIABILITY"]["closure_class"]=="EXACT_CLOSED"
assert laws["XR.FINITE_GROUP_JOINT_INVARIANT_COMPILER"]["closure_class"]=="EXACT_CLOSED"
assert d["finite_group_projector_extension"]["s3_control"]["common_fixed_dimension"]==1
assert d["finite_group_projector_extension"]["s3_control"]["support_recovers_H"] is True
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
