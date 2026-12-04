"""Validate and compile one visual prompt from one generation request."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import atomic_write_json, load_json, validate_schema

HERE = Path(__file__).resolve().parents[1]


def compile_prompt(request: dict) -> str:
    errors = validate_schema(request, HERE / "schemas" / "generation-request.schema.json")
    if errors:
        raise ValueError("Invalid generation request: " + "; ".join(errors))
    reference = Path(request["reference_image"])
    if not reference.is_file():
        raise ValueError(f"Actual reference image is inaccessible: {reference}")
    def bullets(values):
        return "\n".join(f"- {value}" for value in values)
    copy = request["approved_copy"]
    return f"""Create exactly one standalone social creative for reference {request['reference_id']}.

PRODUCT CONTEXT
{request['product_context']}

APPROVED BRAND IDENTITY
{request['brand_system']}

REFERENCE ANALYSIS
{request['reference_analysis']}

REFERENCE-SPECIFIC CONCEPT
{request.get('concept', '')}

EXACT APPROVED COPY
Headline: {copy.get('headline', '')}
Supporting copy: {copy.get('supporting', '')}
CTA: {copy.get('cta', '')}

COMPOSITION CONSTRAINTS
{bullets(request['composition_constraints'])}

VISUAL TREATMENT
{bullets(request['visual_style_constraints'])}

APPROVED COLOR MAPPING
{bullets([str(item) for item in request['color_mapping']])}

ORIGINAL ASSETS
{bullets([str(item) for item in request.get('original_assets', [])])}

TYPOGRAPHY REQUIREMENTS
{bullets(request.get('typography_requirements', []))}

TECHNICAL OUTPUT
{request['output_width']} × {request['output_height']} pixels; {request['output_format']}; one independent file.

NEGATIVE CONSTRAINTS
{bullets(request['negative_prompt'])}

VALIDATION
Preserve this reference's composition and visual treatment. Do not add unrequested elements or unsupported claims. The actual reference image is attached separately to this provider request. Do not create a collage, contact sheet, or multiple creatives in one image.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--prompt-output", type=Path, required=True)
    parser.add_argument("--request-record", type=Path)
    args = parser.parse_args()
    request = load_json(args.request)
    prompt = compile_prompt(request)
    args.prompt_output.parent.mkdir(parents=True, exist_ok=True)
    if args.prompt_output.exists():
        parser.error(f"refusing to overwrite existing prompt: {args.prompt_output}")
    args.prompt_output.write_text(prompt, encoding="utf-8")
    if args.request_record:
        atomic_write_json(args.request_record, request)
    print(f"Compiled one reference-specific prompt: {args.prompt_output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
