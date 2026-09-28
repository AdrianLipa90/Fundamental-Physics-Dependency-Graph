from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_11.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_11"
assert d["authority"]["canon_allowed"] is False
laws={x["id"]:x for x in d["candidate_laws"]}
assert "XR.FINITE_MODULAR_JOINT_COMPILER" in laws
assert "XR.TIME_ORIGIN_GAUGE_QUOTIENT" in laws
assert "XR.MATCHED_PHASE_ORDER_NULL_GATE" in laws
assert "XR.COMMON_CLOCK_NOT_JOINT_HIT" in laws
cc=d["common_clock_vs_joint_hit"]
assert cc["all_current_multih_joint_hit_density_zero"] is True
assert cc["current_multih_nontrivial_word_orbits"] is True
assert set(cc["current_multih_common_clocks"])=={90,180}
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
