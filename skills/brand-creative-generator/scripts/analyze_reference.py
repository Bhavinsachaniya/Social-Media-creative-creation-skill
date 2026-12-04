"""Extract objective image metadata and dominant colors; leave semantic analysis explicit."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import atomic_write_json, require_image_support, sha256_file, validate_schema

SCHEMA = Path(__file__).resolve().parents[1] / "schemas" / "reference-analysis.schema.json"


def analyze(path: Path, reference_id: str | None = None, color_count: int = 8) -> dict:
    image_lib = require_image_support()
    with image_lib.open(path) as im:
        im.load()
        width, height = im.size
        image_format, image_mode = im.format, im.mode
        small = im.convert("RGB").resize((max(1, min(256, width)), max(1, min(256, height))))
        quantized = small.quantize(colors=color_count, method=image_lib.Quantize.MEDIANCUT)
        palette = quantized.getpalette() or []
        counts = quantized.getcolors(256 * 256) or []
        total = sum(count for count, _ in counts) or 1
        colors = []
        for count, palette_index in sorted(counts, reverse=True):
            offset = palette_index * 3
            rgb = palette[offset:offset + 3]
            if len(rgb) == 3:
                colors.append({
                    "hex": "#%02X%02X%02X" % tuple(rgb),
                    "coverage_estimate": round(count / total, 4),
                    "role": "unassigned",
                    "measurement_status": "estimated_from_quantized_pixels",
                })
    sha = sha256_file(path)
    result = {
        "reference_id": reference_id or f"REF-{sha[:12]}",
        "source": {"filename": path.name, "path": str(path.resolve()), "sha256": sha},
        "image": {"width": width, "height": height, "aspect_ratio": round(width / height, 8), "format": image_format, "mode": image_mode},
        "visual_category": None,
        "layout_type": None,
        "elements": [],
        "colors": colors,
        "lighting": {"status": "requires_visual_review"},
        "text_regions": {"status": "requires_visual_review_or_ocr"},
        "confidence": {"pixel_metadata": "high", "color_coverage": "medium", "semantic_layout": "unknown"},
        "review_status": "human_review_required",
    }
    errors = validate_schema(result, SCHEMA)
    if errors:
        raise ValueError("Reference analysis schema errors: " + "; ".join(errors))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--reference-id")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = analyze(args.image, args.reference_id)
    atomic_write_json(args.output, result)
    print(f"Objective image analysis saved: {args.output}; semantic review is still required")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
