"""Deterministically composite an original asset without modifying source files."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

from core import atomic_write_json, sha256_file


def composite(background: Path, asset: Path, output: Path, x: int, y: int,
              width: int | None = None, height: int | None = None) -> dict:
    if output.exists():
        raise FileExistsError(f"refusing to overwrite: {output}")
    with Image.open(background) as bg:
        canvas = bg.convert("RGBA")
    with Image.open(asset) as original:
        layer = original.convert("RGBA")
        source_size = layer.size
    if width is None and height is None:
        width, height = source_size
    elif width is None:
        width = round(source_size[0] * height / source_size[1])
    elif height is None:
        height = round(source_size[1] * width / source_size[0])
    if width < 1 or height < 1:
        raise ValueError("composite dimensions must be positive")
    ratio_error = abs((width / height) - (source_size[0] / source_size[1]))
    if ratio_error > 0.002:
        raise ValueError("requested dimensions distort original aspect ratio")
    layer = layer.resize((width, height), Image.Resampling.LANCZOS)
    if x < 0 or y < 0 or x + width > canvas.width or y + height > canvas.height:
        raise ValueError("asset placement is outside canvas bounds")
    canvas.alpha_composite(layer, (x, y))
    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, format="PNG")
    return {"output": str(output.resolve()), "source_asset": str(asset.resolve()),
            "source_sha256": sha256_file(asset), "transformation": {"x": x, "y": y, "width": width,
            "height": height, "source_width": source_size[0], "source_height": source_size[1],
            "resample": "LANCZOS", "aspect_ratio_preserved": True}, "output_sha256": sha256_file(output)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("background", type=Path)
    parser.add_argument("asset", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--x", type=int, required=True)
    parser.add_argument("--y", type=int, required=True)
    parser.add_argument("--width", type=int)
    parser.add_argument("--height", type=int)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    receipt = composite(args.background, args.asset, args.output, args.x, args.y, args.width, args.height)
    if args.receipt:
        atomic_write_json(args.receipt, receipt)
    print(f"Composite created; original asset unchanged: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
