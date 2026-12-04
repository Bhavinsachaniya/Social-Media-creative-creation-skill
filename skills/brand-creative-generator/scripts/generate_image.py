"""Production generation entry point; refuses to simulate a missing provider."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from core import load_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("prompt", type=Path)
    parser.add_argument("--provider-adapter", help="Installed and reviewed adapter identifier")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    request = load_json(args.request)
    if not args.provider_adapter:
        print(json.dumps({"status": "BLOCKED", "reason": "no production image provider adapter is configured", "reference_id": request.get("reference_id")}, indent=2))
        return 3
    print("No provider adapters are bundled. Register and review the named adapter before invoking generation.")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
