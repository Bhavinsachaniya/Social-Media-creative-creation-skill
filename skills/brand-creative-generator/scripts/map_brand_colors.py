"""Map approved brand hues to reference-role lightness using OKLab; preserve source swatches."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from core import atomic_write_json, load_json


def _linear(v: float) -> float:
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def rgb_to_oklab(hex_color: str) -> tuple[float, float, float]:
    rgb = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
    r, g, b = map(_linear, rgb)
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l_, m_, s_ = math.copysign(abs(l) ** (1/3), l), math.copysign(abs(m) ** (1/3), m), math.copysign(abs(s) ** (1/3), s)
    return (0.2104542553*l_ + 0.7936177850*m_ - 0.0040720468*s_,
            1.9779984951*l_ - 2.4285922050*m_ + 0.4505937099*s_,
            0.0259040371*l_ + 0.7827717662*m_ - 0.8086757660*s_)


def oklab_to_hex(L: float, a: float, b: float) -> str:
    l_ = L + 0.3963377774*a + 0.2158037573*b
    m_ = L - 0.1055613458*a - 0.0638541728*b
    s_ = L - 0.0894841775*a - 1.2914855480*b
    l, m, s = l_**3, m_**3, s_**3
    r =  4.0767416621*l - 3.3077115913*m + 0.2309699292*s
    g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s
    bl = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    def enc(v: float) -> int:
        v = 12.92*v if v <= 0.0031308 else 1.055*(max(v, 0) ** (1/2.4)) - 0.055
        return round(min(1, max(0, v))*255)
    return "#%02X%02X%02X" % (enc(r), enc(g), enc(bl))


def map_colors(brand: dict, reference: dict) -> dict:
    swatches = {item["role"]: item for item in brand.get("palette", []) if item.get("status") == "approved"}
    mappings = []
    for role in reference.get("colors", []):
        brand_role = role.get("brand_role") or role.get("role")
        swatch = swatches.get(brand_role)
        if not swatch:
            continue
        ref_hex = role.get("hex")
        if not isinstance(ref_hex, str) or len(ref_hex) != 7 or not ref_hex.startswith("#"):
            continue
        L_ref, _, _ = rgb_to_oklab(ref_hex)
        _, a_brand, b_brand = rgb_to_oklab(swatch["hex"])
        derived = oklab_to_hex(L_ref, a_brand, b_brand)
        mappings.append({"reference_role": role.get("role", "unassigned"), "brand_role": brand_role,
                         "source_brand_hex": swatch["hex"], "reference_hex": ref_hex,
                         "derived_hex": derived, "status": "creative_color_variation",
                         "method": "brand hue/chroma with reference OKLab lightness"})
    return {"perceptual_space": "OKLab", "brand_swatches_unchanged": True, "mappings": mappings,
            "unmapped_reference_roles": [c.get("role", "unassigned") for c in reference.get("colors", []) if not any(m["reference_role"] == c.get("role", "unassigned") for m in mappings)]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brand_system", type=Path)
    parser.add_argument("reference_analysis", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = map_colors(load_json(args.brand_system), load_json(args.reference_analysis))
    atomic_write_json(args.output, result)
    print(f"Perceptual color mapping saved: {args.output}; mapped={len(result['mappings'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
