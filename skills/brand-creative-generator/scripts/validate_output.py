"""Validate technical output and measurable reference geometry without inventing semantic results."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

from core import atomic_write_json, load_json, sha256_file, validate_schema

HERE = Path(__file__).resolve().parents[1]
WEIGHTS = {"reference_layout_fidelity": 25, "reference_visual_treatment": 20,
           "brand_color_adaptation": 15, "professional_visual_quality": 15,
           "typography_and_marketing_copy": 10, "original_asset_integrity": 10,
           "technical_output_quality": 5}


def _gate(name: str, status: str, evidence: str) -> dict:
    return {"gate": name, "status": status, "evidence": evidence}


def validate(output_path: Path, request: dict, reference_analysis: dict,
             output_analysis: dict | None = None, text_receipt: dict | None = None,
             asset_receipts: list[dict] | None = None, review: dict | None = None,
             max_position_deviation_percent: float = 3,
             max_size_deviation_percent: float = 5) -> dict:
    gates = []
    errors = []
    try:
        with Image.open(output_path) as image:
            image.load()
            actual_size, fmt = image.size, image.format
        expected = (request["output_width"], request["output_height"])
        technical_ok = actual_size == expected and fmt in {"PNG", "JPEG", "WEBP"}
        gates.append(_gate("technical_dimensions_and_format", "pass" if technical_ok else "fail",
                           f"actual={actual_size}/{fmt}; expected={expected}/{request['output_format']}"))
        if not technical_ok:
            errors.append("output dimensions or format do not match request")
    except Exception as exc:
        gates.append(_gate("image_decode", "fail", f"{type(exc).__name__}: {exc}"))
        errors.append("output image cannot be decoded")
        actual_size = None

    target_elements = {e["semantic_id"]: e for e in reference_analysis.get("elements", []) if e.get("bbox_normalized")}
    actual_elements = {e["semantic_id"]: e for e in (output_analysis or {}).get("elements", []) if e.get("bbox_normalized")}
    matched = sorted(target_elements.keys() & actual_elements.keys())
    if matched:
        max_position, max_size = 0.0, 0.0
        geometry_evidence = []
        for semantic_id in matched:
            tx, ty, tw, th = target_elements[semantic_id]["bbox_normalized"]
            ox, oy, ow, oh = actual_elements[semantic_id]["bbox_normalized"]
            pos = max(abs(tx - ox), abs(ty - oy)) * 100
            size = max(abs(ow - tw) / max(tw, 1e-9), abs(oh - th) / max(th, 1e-9)) * 100
            max_position, max_size = max(max_position, pos), max(max_size, size)
            geometry_evidence.append(f"{semantic_id}: position={pos:.2f}%, size={size:.2f}%")
        pos_status = "pass" if max_position <= max_position_deviation_percent else "fail"
        size_status = "pass" if max_size <= max_size_deviation_percent else "fail"
        gates.append(_gate("major_element_position", pos_status, "; ".join(geometry_evidence)))
        gates.append(_gate("major_element_relative_size", size_status, "; ".join(geometry_evidence)))
        if pos_status == "fail" or size_status == "fail": errors.append("measured layout geometry exceeded tolerance")
    else:
        gates.extend([_gate("major_element_position", "unverified", "no matched semantic bounding boxes"),
                      _gate("major_element_relative_size", "unverified", "no matched semantic bounding boxes")])

    copy_values = [v for v in request.get("approved_copy", {}).values() if isinstance(v, str) and v.strip()]
    if not copy_values:
        gates.append(_gate("required_text_accuracy", "not_applicable", "request contains no required copy"))
    elif text_receipt and text_receipt.get("accuracy_status") == "exact_source_text_rendered" and text_receipt.get("text") in copy_values:
        gates.append(_gate("required_text_accuracy", "pass", "receipt confirms exact approved source text"))
    else:
        gates.append(_gate("required_text_accuracy", "unverified", "no exact text-render receipt or OCR verification"))

    asset_rows = request.get("original_assets", [])
    if not asset_rows:
        gates.append(_gate("original_asset_integrity", "not_applicable", "no original assets required by request"))
    elif asset_receipts and len(asset_receipts) >= len(asset_rows):
        integrity = True
        for receipt, asset in zip(asset_receipts, asset_rows):
            if not Path(asset["path"]).is_file() or sha256_file(asset["path"]) != receipt.get("source_sha256"):
                integrity = False
        gates.append(_gate("original_asset_integrity", "pass" if integrity else "fail", "verified source hashes and deterministic composite receipts"))
        if not integrity: errors.append("source asset hash changed or receipt does not match")
    else:
        gates.append(_gate("original_asset_integrity", "unverified", "composite receipts are missing"))

    if review:
        gates.extend(review.get("mandatory_gates", []))
    else:
        gates.extend([_gate("reference_visual_treatment", "unverified", "requires visual comparison"),
                      _gate("brand_color_adaptation", "unverified", "requires visual review"),
                      _gate("professional_visual_quality", "unverified", "requires visual review"),
                      _gate("unsupported_claims", "unverified", "requires product-context review"),
                      _gate("unauthorized_major_elements", "unverified", "requires visual comparison")])
    if any(g["status"] == "fail" for g in gates):
        approval = "rejected"
    elif any(g["status"] == "unverified" for g in gates):
        approval = "review_required"
    else:
        approval = "approved"

    scores = {name: (review or {}).get("scores", {}).get(name, "UNVERIFIED") for name in WEIGHTS}
    if all(isinstance(scores[name], (int, float)) for name in WEIGHTS):
        scores["total"] = round(sum(float(scores[name]) for name in WEIGHTS), 2)
    else:
        scores["total"] = "UNVERIFIED"
    report = {"reference_id": request["reference_id"], "output_path": str(output_path.resolve()),
              "output_sha256": sha256_file(output_path) if output_path.is_file() else None,
              "scores": scores, "mandatory_gates": gates, "approval_status": approval,
              "errors": errors, "reviewed_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")}
    schema_errors = validate_schema(report, HERE / "schemas" / "quality-report.schema.json")
    if schema_errors:
        raise ValueError("quality report schema errors: " + "; ".join(schema_errors))
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("request", type=Path)
    parser.add_argument("reference_analysis", type=Path)
    parser.add_argument("--output-analysis", type=Path)
    parser.add_argument("--text-receipt", type=Path)
    parser.add_argument("--asset-receipts", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    report = validate(args.output, load_json(args.request), load_json(args.reference_analysis),
                      load_json(args.output_analysis) if args.output_analysis else None,
                      load_json(args.text_receipt) if args.text_receipt else None,
                      load_json(args.asset_receipts) if args.asset_receipts else None,
                      load_json(args.review) if args.review else None)
    atomic_write_json(args.report, report)
    print(f"{report['approval_status']}: quality report saved to {args.report}")
    return 0 if report["approval_status"] == "approved" else (2 if report["approval_status"] == "rejected" else 3)


if __name__ == "__main__":
    raise SystemExit(main())
