"""Validate production configuration values and cross-field safety constraints."""
from __future__ import annotations

import argparse
from pathlib import Path

import yaml


def validate(config: dict) -> list[str]:
    errors = []
    if config.get("schema_version") != "1.0.0": errors.append("schema_version must be 1.0.0")
    execution = config.get("execution", {})
    if execution.get("reference_mode") != "strict": errors.append("reference_mode must be strict")
    if execution.get("process_individually") is not True: errors.append("process_individually must be true")
    if execution.get("resume_enabled") is not True: errors.append("resume_enabled must be true")
    if not isinstance(execution.get("concurrency"), int) or execution["concurrency"] < 1: errors.append("concurrency must be a positive integer")
    generation = config.get("generation", {})
    for key in ("allow_collage", "allow_generic_template", "require_actual_reference_attachment"):
        expected = key == "require_actual_reference_attachment"
        if generation.get(key) is not expected: errors.append(f"generation.{key} must be {expected}")
    if generation.get("output_count_per_reference") != 1: errors.append("output_count_per_reference must equal 1")
    validation = config.get("validation", {})
    if validation.get("maximum_corrective_generation_attempts") not in range(0, 4): errors.append("maximum corrective attempts must be between zero and three")
    if validation.get("maximum_position_deviation_percent") != 3: errors.append("default maximum position deviation must be 3 percent")
    if validation.get("maximum_relative_size_deviation_percent") != 5: errors.append("default maximum size deviation must be 5 percent")
    if config.get("output", {}).get("individual_files") is not True: errors.append("individual_files must be true")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    args = parser.parse_args()
    with args.config.open("r", encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    errors = validate(data)
    if errors:
        print("INVALID CONFIGURATION\n" + "\n".join(f"- {e}" for e in errors))
        return 2
    print("Configuration validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
