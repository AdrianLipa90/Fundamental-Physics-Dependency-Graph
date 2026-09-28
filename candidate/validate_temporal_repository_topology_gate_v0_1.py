from __future__ import annotations
import json
from pathlib import Path

d=json.loads(Path(__file__).with_name("FPDG_TEMPORAL_REPOSITORY_TOPOLOGY_GATE_V0_1.json").read_text())
assert d["status"]=="NON_FEDERATED_CANDIDATE_ONLY"
assert d["authority"]["canon_allowed"] is False
states=d["states"]
assert {"ACTIVE","HISTORICAL_ONLY","ARCHIVE_PENDING","REACTIVATED_AMBIGUOUS","ARCHIVED"} <= set(states)
e={x["id"]:x for x in d["evidence"]}
assert e["IDM.TOMBSTONE"]["created_at"] < e["IDM.WSEM_AFTER_TOMBSTONE"]["created_at"]
assert e["IDM.CURRENT_STATE"]["classification"]=="REACTIVATED_AMBIGUOUS"
assert e["METATIME.CURRENT_STATE"]["classification"]=="HISTORICAL_ONLY"
assert e["NOEMA.SPLIT_TOMBSTONES"]["classification"]=="ARCHIVE_PENDING"
assert d["correction_to_prior_candidate"]["replacement_edge_type"]=="ARCHIVE_TOMBSTONE_REQUIRES_CURRENT_RESOLUTION"
print(json.dumps({"status":"PASS","temporal_states":len(states),"canon_allowed":False},sort_keys=True))
