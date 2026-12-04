"""Extract estimated dominant pixel colors without assigning semantic roles."""
from __future__ import annotations

import argparse
from pathlib import Path

from analyze_reference import analyze
from core import atomic_write_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--count", type=int, default=8)
    args = parser.parse_args()
    if not 1 <= args.count <= 32:
        parser.error("--count must be between 1 and 32")
    result = analyze(args.image, color_count=args.count)
    atomic_write_json(args.output, {"source": str(args.image.resolve()), "colors": result["colors"], "note": "Pixel coverage is estimated. Roles remain unassigned until visual review."})
    print(f"Estimated color samples saved: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
