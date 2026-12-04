"""Inventory local reference images without silently excluding invalid inputs."""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from core import atomic_write_json, require_image_support, sha256_file, validate_schema

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}
SCHEMA = Path(__file__).resolve().parents[1] / "schemas" / "reference-inventory.schema.json"


def inventory(root: Path) -> dict:
    image_lib = require_image_support()
    paths = sorted(p for p in root.rglob("*") if p.is_file() and not any(part.casefold() in {".git", "output"} for part in p.relative_to(root).parts[:-1]))
    hash_groups: dict[str, list[Path]] = defaultdict(list)
    name_groups: dict[str, list[Path]] = defaultdict(list)
    rows = []
    for index, path in enumerate(paths, start=1):
        source_hash = sha256_file(path)
        hash_groups[source_hash].append(path)
        name_groups[path.name.casefold()].append(path)
        row = {
            "reference_id": f"REF-{index:04d}-{source_hash[:8]}",
            "path": str(path.resolve()), "filename": path.name,
            "file_type": path.suffix.lower(), "file_size": path.stat().st_size,
            "sha256": source_hash, "width": None, "height": None,
            "aspect_ratio": None, "color_mode": None, "alpha_channel": False,
            "transparency_coverage": None, "decode_status": "not_checked",
            "duplicate_content": False, "warnings": [],
            "eligibility_status": "eligible", "exclusion_reason": None,
        }
        if row["file_size"] == 0:
            row.update(eligibility_status="excluded", exclusion_reason="empty_file", decode_status="failed")
            rows.append(row)
            continue
        if path.suffix.lower() not in SUPPORTED:
            row.update(eligibility_status="excluded", exclusion_reason="unsupported_file_format", decode_status="not_attempted")
            rows.append(row)
            continue
        try:
            with image_lib.open(path) as img:
                img.verify()
            with image_lib.open(path) as img:
                width, height = img.size
                row.update(width=width, height=height,
                           aspect_ratio=round(width / height, 8) if height else None,
                           color_mode=img.mode, decode_status="ok")
                if width < 1 or height < 1:
                    row.update(eligibility_status="excluded", exclusion_reason="invalid_dimensions")
                if "A" in img.getbands():
                    alpha = img.getchannel("A")
                    row["alpha_channel"] = True
                    alpha_bytes = alpha.tobytes()
                    row["transparency_coverage"] = round(sum(1 for a in alpha_bytes if a < 255) / (width * height), 6)
                    if alpha.getextrema() == (0, 0):
                        row.update(eligibility_status="excluded", exclusion_reason="fully_transparent")
                if row["eligibility_status"] == "eligible":
                    colors = img.convert("RGB").resize((32, 32)).getcolors(1024)
                    if colors and len(colors) == 1:
                        row["warnings"].append("uniform_image_review_required")
                        row["eligibility_status"] = "review_required"
        except Exception as exc:
            row.update(eligibility_status="excluded", exclusion_reason=f"decode_error: {type(exc).__name__}", decode_status="failed")
        rows.append(row)
    for group in hash_groups.values():
        if len(group) > 1:
            duplicates = {str(path.resolve()) for path in group}
            for row in rows:
                if row["path"] in duplicates:
                    row["duplicate_content"] = True
                    row["warnings"].append("duplicate_content_not_auto_excluded")
    for group in name_groups.values():
        if len(group) > 1:
            names = {str(path.resolve()) for path in group}
            for row in rows:
                if row["path"] in names:
                    row["warnings"].append("duplicate_filename_distinct_source_paths")
    result = {
        "schema_version": "1.0.0", "references": rows,
        "counts": {
            "supplied": len(rows),
            "eligible": sum(row["eligibility_status"] == "eligible" for row in rows),
            "review_required": sum(row["eligibility_status"] == "review_required" for row in rows),
            "excluded": sum(row["eligibility_status"] == "excluded" for row in rows),
        },
    }
    errors = validate_schema(result, SCHEMA)
    if errors:
        raise ValueError("Inventory schema errors: " + "; ".join(errors))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference_dir", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.reference_dir.is_dir():
        parser.error(f"reference directory does not exist: {args.reference_dir}")
    result = inventory(args.reference_dir)
    atomic_write_json(args.output, result)
    print(f"Inventory saved: {args.output}; supplied={result['counts']['supplied']} eligible={result['counts']['eligible']} review_required={result['counts']['review_required']} excluded={result['counts']['excluded']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
