from __future__ import annotations
import json
from pathlib import Path

d=json.loads(Path(__file__).with_name("FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_8.json").read_text())
assert d["schema"]=="FPDG_GREMLIN_DIFF_CROSS_REPO_GRAPH_V0_8"
assert d["authority"]["canon_allowed"] is False
assert d["supersedes"]["immutable"] is True

ids={x["id"] for x in d["sources"]}
laws={x["id"] for x in d["candidate_laws"]}
assert {"BIO.FACTOR_WORD_BEHAVIOR","TIR.CANONICAL_FOUNDATION_SPINE"} <= ids
assert {
    "XR.PHASE_WORD_BEHAVIOR_FACTOR_PERIOD",
    "XR.GENERATOR_COMMUTING_CLOSURE",
    "XR.FINITE_RELATIONAL_NULLITY_PROJECTOR_EQUIVALENCE",
    "XR.BINARY_RELATIONAL_LN2_CROSSWALK",
} <= laws

red=d["updated_algebra_phasenav_tir_biontology_reduction"]["reductions"]
assert red["BIONTOLOGY.PHASE_WORD_BEHAVIOR_PERIODS"].startswith("EXACT_FACTOR_DIVISIBILITY")
assert red["BIONTOLOGY.O3_OPERATOR_COMMUTING_DIAGRAMS"].startswith("REDUCED_TO_GENERATOR_LEVEL")
assert red["BIONTOLOGY.O4_BEHAVIORAL_COMMUTING_DIAGRAMS"].startswith("REDUCED_TO_O3_PLUS")
assert red["KAPPA_24PI"].startswith("UNCHANGED_DECLARED_NORMALIZATION")
assert red["XR.REPRESENTATION_PHYSICAL_SPLIT"]=="UNCHANGED_BOUNDARY"

assert all(e["promotion"]=="CANDIDATE_ONLY" for e in d["edges"])
assert d["metrics"]["source_count"]==len(d["sources"])
assert d["metrics"]["candidate_law_count"]==len(d["candidate_laws"])
assert d["metrics"]["edge_count"]==len(d["edges"])

print(json.dumps({"status":"PASS",**d["metrics"],"canon_allowed":False},sort_keys=True))
