from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

SCHEMA = "FPDG_JOINT_DEPENDENCY_EXAMPLE_V0_1"


def _canonical(value) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def compile_joint(row: dict) -> dict:
    if row.get("schema") != SCHEMA:
        raise ValueError("schema")

    members = row.get("member_refs")
    if (
        not isinstance(members, list)
        or len(members) < 2
        or len(set(members)) != len(members)
    ):
        raise ValueError("member_refs")
    if not all(isinstance(item, str) and item.strip() for item in members):
        raise ValueError("member ref")

    if not str(row.get("semantics", "")).startswith("ALL_OF"):
        raise ValueError("semantics")
    if row.get("authority") != "CANDIDATE_ONLY":
        raise ValueError("authority")

    witness = str(row.get("witness_gate") or "").strip()
    target = str(row.get("target_ref") or "").strip()
    if not witness or not target:
        raise ValueError("witness/target")

    key = {
        "joint_id": row["joint_id"],
        "members": sorted(members),
        "target": target,
        "witness": witness,
    }
    digest = hashlib.sha256(_canonical(key)).hexdigest()
    node = f"FPDG.JOINT.{digest[:20]}"

    edges = [
        {
            "from": member,
            "to": node,
            "authority": "CANDIDATE_ONLY",
            "joint_member": True,
        }
        for member in sorted(members)
    ]
    edges.append(
        {
            "from": node,
            "to": target,
            "authority": "CANDIDATE_ONLY",
            "promotion_gate": witness,
            "joint_release": True,
        }
    )

    return {
        "schema": "FPDG_COMPILED_JOINT_NODE_V0_1",
        "joint_node": node,
        "witness_gate": witness,
        "member_refs": sorted(members),
        "target_ref": target,
        "edges": edges,
        "satisfaction": "ALL_MEMBERS_PLUS_WITNESS_REQUIRED",
        "canon_allowed": False,
    }


def main(path: str) -> None:
    result = compile_joint(json.loads(Path(path).read_text()))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1])
