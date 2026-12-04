"""Validate inventory records and optional brand/product JSON inputs."""
from __future__ import annotations

import argparse
from pathlib import Path

from core import load_json, sha256_file, validate_schema

HERE = Path(__file__).resolve().parents[1]


def validate_inputs(inventory_path: Path, brand_path: Path | None = None,
                    product_path: Path | None = None, raw_context_path: Path | None = None) -> list[str]:
    errors: list[str] = []
    inventory = load_json(inventory_path)
    errors.extend("inventory: " + e for e in validate_schema(inventory, HERE / "schemas" / "reference-inventory.schema.json"))
    if not inventory.get("references"):
        errors.append("inventory contains no reference files")
    for row in inventory.get("references", []):
        path = Path(row.get("path", ""))
        if not path.is_file():
            errors.append(f"{row.get('reference_id')}: source file is inaccessible")
        elif sha256_file(path) != row.get("sha256"):
            errors.append(f"{row.get('reference_id')}: source changed after inventory")
        if row.get("eligibility_status") == "excluded" and not row.get("exclusion_reason"):
            errors.append(f"{row.get('reference_id')}: excluded item has no exclusion reason")
    if brand_path:
        errors.extend("brand: " + e for e in validate_schema(load_json(brand_path), HERE / "schemas" / "brand-system.schema.json"))
    if product_path:
        errors.extend("product: " + e for e in validate_schema(load_json(product_path), HERE / "schemas" / "product-context.schema.json"))
    if raw_context_path and (not raw_context_path.is_file() or raw_context_path.stat().st_size == 0):
        errors.append("raw product context is missing or empty")
    if not product_path and not raw_context_path:
        errors.append("provide product-context JSON or non-empty raw context; a website is optional")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--brand-system", type=Path)
    parser.add_argument("--product-context", type=Path)
    parser.add_argument("--raw-context", type=Path)
    args = parser.parse_args()
    errors = validate_inputs(args.inventory, args.brand_system, args.product_context, args.raw_context)
    if errors:
        print("INVALID INPUTS")
        print("\n".join(f"- {error}" for error in errors))
        return 2
    print("Inputs validated. References with review_required status still need human review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
