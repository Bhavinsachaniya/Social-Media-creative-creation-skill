"""Render exact approved copy with a supplied font onto a new output image."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def render(image_path: Path, output: Path, font_path: Path, text: str, x: int, y: int,
           size: int, color: str, max_width: int) -> dict:
    if output.exists():
        raise FileExistsError(f"refusing to overwrite: {output}")
    image = Image.open(image_path).convert("RGBA")
    font = ImageFont.truetype(str(font_path), size)
    box = ImageDraw.Draw(image).multiline_textbbox((x, y), text, font=font, spacing=0)
    if box[2] - box[0] > max_width or box[2] > image.width or box[3] > image.height:
        raise ValueError("text would overflow its requested area or canvas")
    ImageDraw.Draw(image).multiline_text((x, y), text, font=font, fill=color, spacing=0)
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, format="PNG")
    return {"output": str(output.resolve()), "font": str(font_path.resolve()), "text": text,
            "bbox": list(box), "accuracy_status": "exact_source_text_rendered", "source_image": str(image_path.resolve())}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("font", type=Path)
    parser.add_argument("text")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--x", type=int, required=True)
    parser.add_argument("--y", type=int, required=True)
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--color", default="#000000")
    parser.add_argument("--max-width", type=int, required=True)
    args = parser.parse_args()
    receipt = render(args.image, args.output, args.font, args.text, args.x, args.y, args.size, args.color, args.max_width)
    print(f"Exact copy rendered with supplied font: {receipt['output']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
