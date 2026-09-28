from __future__ import annotations
import json
from pathlib import Path

p=Path(__file__).with_name("FPDG_PHASE_DOMAIN_GATE_V0_1.json")
d=json.loads(p.read_text())
assert d["status"]=="NON_FEDERATED_CANDIDATE_ONLY"
assert d["authority"]["canon_allowed"] is False
assert d["mathematical_domain"]["exact_statement"]
assert len(d["source_evidence"])>=4
assert set(d["proposed_contract"]["status_values"])=={"DEFINED","DEGENERATE","UNDEFINED"}
assert d["proposed_contract"]["exact_zero_rule"].startswith("magnitude == 0")
samples=d["numerical_witness"]["samples"]
assert len(samples)>=2
assert samples[0]["mean_phase"]*samples[1]["mean_phase"]<0
assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["graph_relations"])
print(json.dumps({"status":"PASS","sources":len(d["source_evidence"]),"relations":len(d["graph_relations"]),"canon_allowed":False},sort_keys=True))
