"""Fail closed unless a real provider capability report satisfies the request."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import load_json, require_image_support, validate_schema

HERE = Path(__file__).resolve().parents[1]


def check(request: dict, capabilities: dict | None) -> list[str]:
    reasons = []
    require_image_support()
    errors = validate_schema(request, HERE / "schemas" / "generation-request.schema.json")
    reasons.extend("request schema: " + e for e in errors)
    if not Path(request.get("reference_image", "")).is_file():
        reasons.append("actual reference file is not accessible")
    if capabilities is None:
        return reasons + ["no real provider capability report is configured"]
    required_true = ("reference_attachment", "reference_conditioning", "independent_output", "output_file_access", "authentication_ready", "within_rate_limit")
    for key in required_true:
        if capabilities.get(key) is not True:
            reasons.append(f"provider does not verify required capability: {key}")
    if request.get("output_format") not in capabilities.get("supported_formats", []):
        reasons.append("requested format is not listed as supported")
    width, height = request.get("output_width"), request.get("output_height")
    maximum = capabilities.get("maximum_resolution")
    if maximum and (width > maximum[0] or height > maximum[1]):
        reasons.append("requested output exceeds provider maximum resolution")
    return reasons


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--capabilities", type=Path, help="Verified adapter capability report; omitted means no provider")
    args = parser.parse_args()
    request = load_json(args.request)
    capabilities = load_json(args.capabilities) if args.capabilities else None
    reasons = check(request, capabilities)
    if reasons:
        print("GENERATION BLOCKED")
        print("\n".join(f"- {reason}" for reason in reasons))
        return 2
    print(f"Provider capabilities verified for {capabilities['provider_id']}; reference attachment must still be verified in the returned generation receipt.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
