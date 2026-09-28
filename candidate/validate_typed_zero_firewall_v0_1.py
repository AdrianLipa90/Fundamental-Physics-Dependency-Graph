from __future__ import annotations
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name("FPDG_TYPED_ZERO_FIREWALL_V0_1.json").read_text())
assert d["status"]=="NON_FEDERATED_CANDIDATE_ONLY"
assert d["authority"]["canon_allowed"] is False
ids={x["id"] for x in d["source_evidence"]}
assert {"INF.CARTAN_SUSY_ZERO_SPLIT","RZDP.EXCEPTIONAL_ZERO_SPLIT","NOEMA.PHASE_ZERO_DOMAIN","RFC.NULLSPACE_ZERO_RESPONSE"} <= ids
req=set(d["zero_record_contract"]["required_fields"])
assert {"operator_or_section_id","zero_kind","comparison_map","provenance"} <= req
assert "AMPLITUDE_ZERO" in d["zero_record_contract"]["zero_kinds"]
assert all(x["promotion"]=="CANDIDATE_ONLY" for x in d["graph_relations"])
print(json.dumps({"status":"PASS","sources":len(ids),"zero_kinds":len(d["zero_record_contract"]["zero_kinds"]),"canon_allowed":False},sort_keys=True))
