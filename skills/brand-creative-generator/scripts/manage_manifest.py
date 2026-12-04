"""Create and update crash-safe per-reference execution manifests."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import atomic_write_json, load_json, sha256_file, utc_now, validate_schema

HERE = Path(__file__).resolve().parents[1]
STATES = {"DISCOVERED", "VALIDATED", "ANALYZED", "PROMPT_COMPILED", "READY", "GENERATING", "GENERATED", "COMPOSITING", "VALIDATING", "CORRECTION_REQUIRED", "APPROVED", "SAVED", "UPLOAD_PENDING", "UPLOADED", "BLOCKED", "FAILED", "EXCLUDED"}
TRANSITIONS = {
    "DISCOVERED": {"VALIDATED", "BLOCKED", "EXCLUDED"}, "VALIDATED": {"ANALYZED", "BLOCKED"},
    "ANALYZED": {"PROMPT_COMPILED", "BLOCKED"}, "PROMPT_COMPILED": {"READY", "BLOCKED"},
    "READY": {"GENERATING", "BLOCKED"}, "GENERATING": {"GENERATED", "CORRECTION_REQUIRED", "FAILED", "BLOCKED"},
    "GENERATED": {"COMPOSITING", "VALIDATING", "BLOCKED"}, "COMPOSITING": {"VALIDATING", "CORRECTION_REQUIRED", "FAILED"},
    "VALIDATING": {"APPROVED", "CORRECTION_REQUIRED", "FAILED", "BLOCKED"},
    "CORRECTION_REQUIRED": {"GENERATING", "COMPOSITING", "FAILED", "BLOCKED"},
    "APPROVED": {"SAVED"}, "SAVED": {"UPLOAD_PENDING"}, "UPLOAD_PENDING": {"UPLOADED", "FAILED"},
    "UPLOADED": set(), "BLOCKED": {"DISCOVERED"}, "FAILED": set(), "EXCLUDED": set(),
}


def create_manifest(run_id: str, config_path: Path, entries: list[dict], brand_path: Path | None = None, context_path: Path | None = None) -> dict:
    refs = {}
    for item in entries:
        ref_id = item["reference_id"]
        refs[ref_id] = {"reference_id": ref_id, "state": "DISCOVERED", "attempt_count": 0,
                        "source_hash": item["sha256"], "output_hash": None, "output_path": None,
                        "quality_report_path": None, "failure_category": None, "failure_message": None,
                        "provider_request_id": None, "last_operation": "inventory", "history": [{"state": "DISCOVERED", "at": utc_now()}]}
    manifest = {"schema_version": "1.0.0", "run_id": run_id, "created_at": utc_now(),
                "configuration_hash": sha256_file(config_path),
                "brand_system_hash": sha256_file(brand_path) if brand_path else None,
                "product_context_hash": sha256_file(context_path) if context_path else None,
                "references": refs}
    errors = validate_schema(manifest, HERE / "schemas" / "execution-manifest.schema.json")
    if errors:
        raise ValueError("Manifest schema errors: " + "; ".join(errors))
    return manifest


def transition(manifest: dict, reference_id: str, target: str, **updates) -> dict:
    if target not in STATES:
        raise ValueError(f"unknown state: {target}")
    row = manifest["references"][reference_id]
    current = row["state"]
    if target not in TRANSITIONS[current]:
        raise ValueError(f"invalid state transition {current} -> {target} for {reference_id}")
    row.update(updates)
    row["state"] = target
    row["last_operation"] = updates.get("last_operation", target.lower())
    row["history"].append({"state": target, "at": utc_now()})
    errors = validate_schema(manifest, HERE / "schemas" / "execution-manifest.schema.json")
    if errors:
        raise ValueError("Manifest schema errors: " + "; ".join(errors))
    return manifest


def verify_saved_outputs(manifest: dict) -> list[str]:
    issues = []
    for ref_id, row in manifest["references"].items():
        if row["state"] not in {"SAVED", "UPLOAD_PENDING", "UPLOADED"}:
            continue
        path = Path(row.get("output_path") or "")
        if not path.is_file():
            issues.append(f"{ref_id}: saved output missing")
        elif sha256_file(path) != row.get("output_hash"):
            issues.append(f"{ref_id}: saved output hash changed")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("inventory", type=Path)
    init.add_argument("config", type=Path)
    init.add_argument("--run-id", required=True)
    init.add_argument("--output", type=Path, required=True)
    transition_p = sub.add_parser("transition")
    transition_p.add_argument("manifest", type=Path)
    transition_p.add_argument("reference_id")
    transition_p.add_argument("target")
    transition_p.add_argument("--failure-category")
    transition_p.add_argument("--failure-message")
    verify = sub.add_parser("verify")
    verify.add_argument("manifest", type=Path)
    args = parser.parse_args()
    if args.command == "init":
        data = load_json(args.inventory)
        manifest = create_manifest(args.run_id, args.config, data["references"])
        atomic_write_json(args.output, manifest)
        return 0
    manifest = load_json(args.manifest)
    if args.command == "transition":
        try:
            transition(manifest, args.reference_id, args.target,
                       failure_category=args.failure_category, failure_message=args.failure_message)
        except ValueError as exc:
            parser.error(str(exc))
        atomic_write_json(args.manifest, manifest)
        return 0
    issues = verify_saved_outputs(manifest)
    print("\n".join(issues) if issues else "Saved outputs and hashes verified.")
    return 2 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
