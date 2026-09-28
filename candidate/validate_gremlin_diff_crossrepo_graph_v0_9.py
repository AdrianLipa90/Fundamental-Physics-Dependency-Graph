from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_9.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_9"
assert d["authority"]["canon_allowed"] is False
assert d["supersedes"]["immutable"] is True
ids={x["id"] for x in d["sources"]}
laws={x["id"] for x in d["candidate_laws"]}
assert "TIR.PRETIME_HALFSTEP_SUCCESSOR" in ids
assert "XR.FINITE_PHASE_CLOCK_TWO_SECTOR_LIFT" in laws
p=d["pretime_phase_double_cover"]
assert p["local_validation"]=="PASS_L_1_TO_100_ALL_STATES"
assert p["existing_runtime_mutated"] is False
assert p["physical_time_claim"] is False
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
