from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_12.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_12"
assert d["authority"]["canon_allowed"] is False
laws={x["id"]:x for x in d["candidate_laws"]}
ln2=laws["XR.BINARY_RELATIONAL_LN2_CROSSWALK"]
assert "BIO.BINARY_BEHAVIOR_LN2_CONTROL" in ln2["exact_source_scope"]
assert d["ln2_crosswalk_v12"]["mechanism_identity"] is False
assert d["ln2_crosswalk_v12"]["physical_identity"] is False
assert d["ln2_crosswalk_v12"]["numeric_residual_biontology_vs_ln2"]==0.0
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
