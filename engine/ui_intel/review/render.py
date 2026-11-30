"""uid render — chụp UI ở nhiều viewport/theme để agent (và người) NHÌN kết quả thật."""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..validate.browser import launch, to_url

VIEWPORTS = {"phone": (390, 844), "tablet": (820, 1180), "desktop": (1280, 800), "wide": (1440, 900)}


def slug(target: str) -> str:
    s = re.sub(r"^(https?|file)://", "", target)
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[-60:] or "page"


def _set_theme(page, theme: str):
    # hỗ trợ cả 2 cách đổi theme phổ biến: prefers-color-scheme và data-theme trên <html>
    page.emulate_media(color_scheme="dark" if theme == "dark" else "light")
    if theme in ("dark", "high-contrast"):
        page.evaluate("t => document.documentElement.setAttribute('data-theme', t)", theme)
    page.wait_for_timeout(120)


def render(target: str, out: Path, sizes=("phone", "desktop"), themes=("light",), full_page=True, scale=1,
           actions: list[dict] | None = None, measure=True) -> dict:
    """Chụp ảnh + (tuỳ chọn) đo polish trên cùng trang để critique không phải mở lại trình duyệt."""
    from ..validate.polish import measure_page
    out.mkdir(parents=True, exist_ok=True)
    pw, browser = launch()
    shots, metrics, errors = [], {}, []
    try:
        for size in sizes:
            w, h = VIEWPORTS[size] if size in VIEWPORTS else tuple(int(x) for x in size.split("x"))
            for theme in themes:
                ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale, reduced_motion="reduce",
                                          has_touch=size in ("phone", "tablet"))
                page = ctx.new_page()
                errs: list[str] = []
                page.on("pageerror", lambda e, errs=errs: errs.append(str(e)))
                page.on("console", lambda m, errs=errs: m.type == "error" and errs.append(m.text))
                page.goto(to_url(target), wait_until="load", timeout=30000)
                page.wait_for_timeout(300)
                if theme != "light":
                    _set_theme(page, theme)
                for act in actions or []:
                    (op, arg), = act.items()
                    getattr(page, op)(*arg) if isinstance(arg, list) else getattr(page, op)(arg)
                    page.wait_for_timeout(200)
                name = f"{size}-{theme}.png"
                page.screenshot(path=str(out / name), full_page=full_page)
                info = page.evaluate("() => ({scrollWidth: document.documentElement.scrollWidth, vw: document.documentElement.clientWidth, h: document.documentElement.scrollHeight})")
                shots.append({"file": name, "size": size, "theme": theme, "viewport": f"{w}x{h}", **info, "overflow": info["scrollWidth"] > info["vw"] + 1})
                if measure:
                    metrics[f"{size}/{theme}"] = measure_page(page)
                errors += [f"[{size}/{theme}] {e}" for e in errs]
                ctx.close()
    finally:
        browser.close()
        pw.stop()
    manifest = {"target": target, "shots": shots, "js_errors": errors[:20]}
    (out / "render.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    if measure:
        (out / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False), encoding="utf-8")
    return {**manifest, "metrics": metrics}
