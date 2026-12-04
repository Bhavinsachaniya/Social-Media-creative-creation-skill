"""Inspect and resume a run by preserving verified outputs and reporting stale inputs."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import load_json, sha256_file
from manage_manifest import verify_saved_outputs


def inspect_resume(manifest: dict, inventory: dict) -> dict:
    current = {row["reference_id"]: row for row in inventory["references"]}
    completed, resumable, stale, missing = [], [], [], []
    for ref_id, row in manifest["references"].items():
        now = current.get(ref_id)
        if now is None or now["sha256"] != row["source_hash"]:
            stale.append(ref_id)
            continue
        if row["state"] in {"SAVED", "UPLOADED"}:
            completed.append(ref_id)
        elif row["state"] not in {"FAILED", "BLOCKED", "EXCLUDED"}:
            resumable.append(ref_id)
        else:
            missing.append(ref_id)
    issues = verify_saved_outputs(manifest)
    return {"completed": completed, "resumable": resumable, "stale_source": stale,
            "terminal_unfinished": missing, "output_integrity_issues": issues}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    report = inspect_resume(load_json(args.manifest), load_json(args.inventory))
    import json
    print(json.dumps(report, indent=2))
    return 2 if report["stale_source"] or report["output_integrity_issues"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
