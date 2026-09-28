from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_6.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_6"
assert d["authority"]["canon_allowed"] is False
ids={x["id"] for x in d["sources"]}
laws={x["id"] for x in d["candidate_laws"]}
assert {"ALG.RELATIONAL_PROJECTOR_CALCULUS_V011","PHASENAV.RELATIONAL_PROJECTOR_BRIDGE_V014"} <= ids
assert "XR.NESTED_PROJECTOR_CHAIN_CLOSURE" in laws
red=d["algebra_phasenav_reduction"]["gate_status"]
assert red["XR.JOINT_SUPPORT_FIREWALL"].startswith("SOLVED_ON_NESTED_PROJECTOR_CHAIN")
assert red["XR.TYPED_ZERO_FIREWALL"].startswith("SOLVED_FOR_RELATIONAL_PROJECTOR_ZERO")
assert red["XR.PHASE_DOMAIN_GATE"].startswith("BYPASSED_FOR_PROJECTOR_ZERO_INFORMATION")
assert red["XR.ONE_WAY_ADAPTER_GATE"]=="UNCHANGED_BOUNDARY"
assert red["XR.REPRESENTATION_PHYSICAL_SPLIT"]=="UNCHANGED_BOUNDARY"
assert d["algebra_phasenav_reduction"]["local_replay"]["max_decomposition_residual"]==0.0
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
