from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_7.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_7"
assert d["authority"]["canon_allowed"] is False
ids={x["id"] for x in d["sources"]}
laws={x["id"] for x in d["candidate_laws"]}
assert "ARPL.CYCLIC_SUBGROUP_IDENTIFIABILITY" in ids
assert "XR.ARPL_CYCLIC_SUBGROUP_IDENTIFIABILITY_CLOSURE" in laws
s=d["arpl_identifiability_closure"]["status"]
assert s.startswith("SOLVED_FOR_DISCRETE_ARPL_SUBGROUP_CHAIN")
assert d["algebra_phasenav_reduction"]["gate_status"]["XR.IDENTIFIABILITY_RANK_GATE"].startswith("SOLVED_FOR_DISCRETE_ARPL_SUBGROUP_CHAIN")
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
