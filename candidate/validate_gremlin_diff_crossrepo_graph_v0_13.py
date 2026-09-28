from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_13.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_13"
assert d["authority"]["canon_allowed"] is False
src={x["id"] for x in d["sources"]}
assert "PHASENAV.V014_TARGETED_EXECUTION" in src
p=d["phasenav_v014_execution"]
assert p["inherited_v02_v12_local_execution"] is False
assert len(p["fail_closed"])==5
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
