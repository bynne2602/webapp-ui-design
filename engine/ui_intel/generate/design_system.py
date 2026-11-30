"""uid tokens generate: brand color + preset → bộ token DTCG (primitive brand ramp + semantic light/dark) đã kiểm contrast."""
from __future__ import annotations

import colorsys
import json
from pathlib import Path

from ..validate.contrast import ratio

STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
LIGHTNESS = [0.97, 0.94, 0.86, 0.76, 0.64, 0.53, 0.45, 0.37, 0.29, 0.22, 0.14]


def ramp(hex_color: str) -> dict[int, str]:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, _, sat = colorsys.rgb_to_hls(r, g, b)
    out = {}
    for step, L in zip(STEPS, LIGHTNESS):
        s = sat * (0.75 if L > 0.9 or L < 0.2 else 1.0)
        rr, gg, bb = colorsys.hls_to_rgb(hue, L, min(1.0, s))
        out[step] = "#%02x%02x%02x" % (round(rr * 255), round(gg * 255), round(bb * 255))
    return out


def pick(rmp: dict[int, str], on: str, need=4.5, prefer=(600, 700, 500, 800, 900)) -> int:
    for s in prefer:
        if ratio(on, rmp[s]) >= need:
            return s
    return 900


def generate(brand: str, preset: str = "minimal", name: str = "brand") -> dict:
    rmp = ramp(brand)
    light_step = pick(rmp, "#ffffff")
    dark_step = pick(rmp, "#0b0d12", prefer=(300, 400, 200, 500))
    prim = {"color": {"$type": "color", name: {str(k): {"$value": v} for k, v in rmp.items()}}}
    def sem(step, hover, on, link):
        return {"color": {"$type": "color", "action": {
            "primary": {"$value": f"{{color.{name}.{step}}}"}, "primary-hover": {"$value": f"{{color.{name}.{hover}}}"},
            "on-primary": {"$value": on}},
            "text": {"link": {"$value": f"{{color.{name}.{link}}}"}},
            "focus": {"ring": {"$value": f"{{color.{name}.{step}}}"}}}}
    light = sem(light_step, min(950, STEPS[STEPS.index(light_step) + 1]), "#ffffff", max(light_step, 700) if ratio(rmp[max(light_step, 700)], "#ffffff") >= 4.5 else 800)
    dark = sem(dark_step, STEPS[max(0, STEPS.index(dark_step) - 1)], "#0b0d12", dark_step)
    preset_doc = {
        "$description": f"Sinh bởi `uid tokens generate --brand-color {brand} --preset {preset}`",
        **prim, **light,
        "$extensions": {"dev.uid": {"base_preset": preset, "themes": {"dark": dark}}},
    }
    report = {"brand": brand, "ramp": rmp, "light_primary": rmp[light_step], "dark_primary": rmp[dark_step],
              "contrast": {"light on-primary": ratio("#ffffff", rmp[light_step]), "dark on-primary": ratio("#0b0d12", rmp[dark_step])}}
    return {"tokens": preset_doc, "report": report}


def write(doc: dict, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out
