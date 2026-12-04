"""Run independent, resumable reference generations through a verified provider adapter."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path
from typing import Callable

from PIL import Image

from core import atomic_write_json, load_json, sha256_file, utc_now, validate_schema
from compile_prompt import compile_prompt
from composite_assets import composite
from manage_manifest import create_manifest, transition, verify_saved_outputs
from render_typography import render
from providers.base_provider import GenerationResult, ImageProvider

HERE = Path(__file__).resolve().parents[1]
WEIGHTS = {"reference_layout_fidelity": 25, "reference_visual_treatment": 20,
           "brand_color_adaptation": 15, "professional_visual_quality": 15,
           "typography_and_marketing_copy": 10, "original_asset_integrity": 10,
           "technical_output_quality": 5}


def _report_passes(report: dict, target: float = 95) -> bool:
    errors = validate_schema(report, HERE / "schemas" / "quality-report.schema.json")
    if errors:
        return False
    if report["approval_status"] != "approved" or float(report["scores"]["total"]) < target:
        return False
    return all(gate["status"] in {"pass", "not_applicable"} for gate in report["mandatory_gates"])


def _normalize_report(report: dict, ref_id: str, output: Path) -> dict:
    score_rows = report.get("scores", {})
    total = 0.0
    applicable_max = 0.0
    for name, maximum in WEIGHTS.items():
        value = score_rows.get(name, "NOT_APPLICABLE")
        if value == "NOT_APPLICABLE":
            continue
        value = float(value)
        if not 0 <= value <= maximum:
            raise ValueError(f"score {name} must be between 0 and {maximum}")
        total += value
        applicable_max += maximum
    score_rows["total"] = round(total / applicable_max * 100, 2) if applicable_max else 0
    report.update(reference_id=ref_id, output_path=str(output.resolve()), scores=score_rows,
                  reviewed_at=report.get("reviewed_at", utc_now()))
    return report


def _pick_pilot(rows: list[dict], count: int = 3) -> list[dict]:
    chosen, seen = [], set()
    for row in rows:
        analysis = row["analysis"]
        category = analysis.get("visual_category")
        if category and category not in seen:
            chosen.append(row)
            seen.add(category)
            if len(chosen) == count:
                return chosen
    for row in rows:
        if row not in chosen:
            chosen.append(row)
            if len(chosen) == min(count, len(rows)):
                break
    return chosen


def execute_batch(*, inventory_path: Path, request_dir: Path, run_dir: Path,
                  config_path: Path, provider: ImageProvider | None,
                  reviewer: Callable[[Path, dict, dict], dict] | None,
                  max_corrections: int = 3, target_score: float = 95) -> dict:
    inventory = load_json(inventory_path)
    if max_corrections < 0 or max_corrections > 3:
        raise ValueError("max_corrections must be between 0 and 3")
    for directory in ("Final", "Reference-Analysis", "Compiled-Prompts", "Generation-Requests", "Quality-Reports", "Rejected", "Logs"):
        (run_dir / directory).mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "execution-manifest.json"
    if manifest_path.exists():
        manifest = load_json(manifest_path)
        issues = verify_saved_outputs(manifest)
        if issues:
            raise ValueError("Cannot resume: " + "; ".join(issues))
    else:
        manifest = create_manifest(f"RUN-{run_dir.name}", config_path, inventory["references"])
        atomic_write_json(manifest_path, manifest)

    def set_state(reference_id: str, target: str, **updates) -> None:
        transition(manifest, reference_id, target, **updates)
        atomic_write_json(manifest_path, manifest)

    candidates = []
    for item in inventory["references"]:
        row = manifest["references"][item["reference_id"]]
        if row["state"] in {"SAVED", "UPLOADED", "EXCLUDED", "FAILED"}:
            continue
        if row["state"] == "BLOCKED":
            set_state(item["reference_id"], "DISCOVERED", failure_category=None, failure_message=None, last_operation="resume_after_block")
        if item["eligibility_status"] == "excluded":
            set_state(item["reference_id"], "EXCLUDED", failure_category="invalid_input", failure_message=item.get("exclusion_reason"))
            continue
        if item["eligibility_status"] != "eligible":
            set_state(item["reference_id"], "BLOCKED", failure_category="manual_review", failure_message="reference inventory requires human review")
            continue
        request_path = request_dir / f"{item['reference_id']}.json"
        if not request_path.is_file():
            set_state(item["reference_id"], "BLOCKED", failure_category="missing_input", failure_message=f"missing generation request: {request_path}")
            continue
        request = load_json(request_path)
        errors = validate_schema(request, HERE / "schemas" / "generation-request.schema.json")
        if errors:
            set_state(item["reference_id"], "BLOCKED", failure_category="invalid_input", failure_message="; ".join(errors))
            continue
        source_path = Path(item["path"])
        if request["reference_id"] != item["reference_id"] or Path(request["reference_image"]).resolve() != source_path.resolve() or sha256_file(source_path) != item["sha256"]:
            set_state(item["reference_id"], "BLOCKED", failure_category="source_mismatch", failure_message="request reference does not match inventoried source")
            continue
        analysis_path = Path(request["reference_analysis"])
        if not analysis_path.is_file():
            set_state(item["reference_id"], "BLOCKED", failure_category="missing_analysis", failure_message="reference analysis file is missing")
            continue
        analysis = load_json(analysis_path)
        if analysis.get("review_status") != "reviewed":
            set_state(item["reference_id"], "BLOCKED", failure_category="manual_review", failure_message="semantic reference analysis has not been reviewed")
            continue
        if row["state"] == "DISCOVERED": set_state(item["reference_id"], "VALIDATED")
        if row["state"] == "VALIDATED": set_state(item["reference_id"], "ANALYZED")
        if row["state"] == "ANALYZED": set_state(item["reference_id"], "PROMPT_COMPILED")
        if row["state"] == "PROMPT_COMPILED": set_state(item["reference_id"], "READY")
        candidates.append({"item": item, "request": request, "analysis": analysis, "request_path": request_path})

    if not candidates:
        atomic_write_json(manifest_path, manifest)
        return manifest
    if provider is None or reviewer is None:
        reason = "verified image provider unavailable" if provider is None else "quality reviewer unavailable"
        for row in candidates:
            set_state(row["item"]["reference_id"], "BLOCKED", failure_category="capability_unavailable", failure_message=reason)
        atomic_write_json(manifest_path, manifest)
        return manifest
    caps = provider.capabilities()
    missing = [name for name in ("reference_attachment", "reference_conditioning", "independent_output", "output_file_access", "authentication_ready", "within_rate_limit") if getattr(caps, name, False) is not True]
    if missing:
        for row in candidates:
            set_state(row["item"]["reference_id"], "BLOCKED", failure_category="unsupported_capability", failure_message=", ".join(missing))
        atomic_write_json(manifest_path, manifest)
        return manifest

    pilot_size = min(3, len(candidates))
    pilot = _pick_pilot(candidates, pilot_size) if len(candidates) >= 3 else candidates[:1]
    order = pilot + [row for row in candidates if row not in pilot]

    def process(row: dict) -> bool:
        ref = row["item"]["reference_id"]
        req = row["request"]
        prompt = compile_prompt(req)
        prompt_path = run_dir / "Compiled-Prompts" / f"{ref}.md"
        prompt_path.write_text(prompt, encoding="utf-8")
        output = run_dir / "Final" / f"POST-{ref}.png"
        if output.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {output}")
        correction = None
        for attempt in range(max_corrections + 1):
            mrow = manifest["references"][ref]
            if mrow["state"] in {"READY", "CORRECTION_REQUIRED"}:
                set_state(ref, "GENERATING", attempt_count=mrow["attempt_count"] + 1)
            working = run_dir / "Logs" / f".{ref}-attempt-{attempt + 1}.png"
            try:
                result = provider.generate(reference_path=Path(req["reference_image"]), reference_id=ref,
                                           prompt=prompt, width=req["output_width"], height=req["output_height"],
                                           output_path=working, correction_instructions=correction)
                if not isinstance(result, GenerationResult):
                    raise TypeError("provider returned an invalid generation receipt")
                if result.attached_reference_ids != (ref,):
                    raise ValueError("provider receipt does not confirm the actual reference attachment")
                effective = result.effective_request or {}
                if (effective.get("reference_id") != ref or effective.get("reference_sha256") != row["item"]["sha256"] or
                        effective.get("output_count") != 1 or effective.get("width") != req["output_width"] or
                        effective.get("height") != req["output_height"]):
                    raise ValueError("provider effective request does not confirm exact reference and output constraints")
                safe_effective = {key: effective[key] for key in
                                  ("reference_id", "reference_sha256", "output_count", "width", "height")}
                if not result.output_path.is_file():
                    raise FileNotFoundError("provider did not create its reported output file")
                with Image.open(result.output_path) as generated:
                    generated.load()
                    if generated.size != (req["output_width"], req["output_height"]):
                        raise ValueError("provider output dimensions do not match the request")
                    if generated.format not in {"PNG", "JPEG", "WEBP"}:
                        raise ValueError("provider output format is unsupported")
                set_state(ref, "GENERATED", provider_request_id=result.request_id,
                          effective_provider_request=safe_effective)
                current_path = result.output_path
                receipts = []
                for index, asset in enumerate(req.get("original_assets", [])):
                    composite_path = run_dir / "Logs" / f".{ref}-composite-{attempt + 1}-{index}.png"
                    receipt = composite(current_path, Path(asset["path"]), composite_path,
                                        asset["x"], asset["y"], asset.get("width"), asset.get("height"))
                    receipts.append(receipt)
                    current_path = composite_path
                if receipts:
                    set_state(ref, "COMPOSITING")
                for index, text_layer in enumerate(req.get("text_layers", [])):
                    text_path = run_dir / "Logs" / f".{ref}-text-{attempt + 1}-{index}.png"
                    render(current_path, text_path, Path(text_layer["font_path"]), text_layer["text"],
                           text_layer["x"], text_layer["y"], text_layer["size"], text_layer["color"], text_layer["max_width"])
                    current_path = text_path
                set_state(ref, "VALIDATING")
                report = _normalize_report(reviewer(current_path, req, {"asset_receipts": receipts}), ref, current_path)
                report_path = run_dir / "Quality-Reports" / f"{ref}.json"
                atomic_write_json(report_path, report)
                if _report_passes(report, target_score):
                    shutil.copy2(current_path, output)
                    set_state(ref, "APPROVED")
                    set_state(ref, "SAVED", output_path=str(output.resolve()),
                               output_hash=sha256_file(output), quality_report_path=str(report_path.resolve()))
                    atomic_write_json(manifest_path, manifest)
                    return True
                correction = report.get("correction_instructions")
                if attempt >= max_corrections or not correction:
                    set_state(ref, "FAILED", failure_category="quality_gate", failure_message="mandatory gate failed or score below threshold")
                    shutil.copy2(current_path, run_dir / "Rejected" / f"{ref}-attempt-{attempt + 1}.png")
                    atomic_write_json(manifest_path, manifest)
                    return False
                set_state(ref, "CORRECTION_REQUIRED")
            except Exception as exc:
                state = manifest["references"][ref]["state"]
                if state == "GENERATING":
                    set_state(ref, "FAILED", failure_category="provider_or_output", failure_message=f"{type(exc).__name__}: {exc}")
                elif state in {"GENERATED", "COMPOSITING", "VALIDATING"}:
                    set_state(ref, "FAILED", failure_category="production", failure_message=f"{type(exc).__name__}: {exc}")
                atomic_write_json(manifest_path, manifest)
                return False
        return False

    for row in order:
        if not process(row):
            for remaining in order[order.index(row) + 1:]:
                ref = remaining["item"]["reference_id"]
                if manifest["references"][ref]["state"] == "READY":
                    set_state(ref, "BLOCKED", failure_category="pilot_or_pipeline_failure", failure_message="production paused after an earlier reference failed")
            atomic_write_json(manifest_path, manifest)
            break
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--requests", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--config", type=Path, default=HERE / "config" / "default-config.yaml")
    parser.add_argument("--provider-adapter", help="No built-in production adapter is registered")
    args = parser.parse_args()
    print("No production adapter can be instantiated by this CLI. Use the trusted provider-neutral Python API with a reviewed adapter; no image was generated.")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
