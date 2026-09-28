from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_5.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_5"
assert d["authority"]["canon_allowed"] is False
assert d["supersedes"]["immutable"] is True
ids={x["id"] for x in d["sources"]}
laws={x["id"] for x in d["candidate_laws"]}
assert {"INF.CARTAN_SUSY_ZERO_SPLIT","RZDP.EXCEPTIONAL_ZERO_SPLIT","DICT.PHASE_KERNEL","IDM.TEMPORAL_ARCHIVE_CONFLICT"} <= ids
assert {"XR.TYPED_ZERO_FIREWALL","XR.PHASE_DOMAIN_GATE","XR.TEMPORAL_TOPOLOGY_AUTHORITY"} <= laws
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])
print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
