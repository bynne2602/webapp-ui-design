"""Khung layout HTML theo lay.* đã resolve cho form factor — điểm khởi đầu, không phải thiết kế hoàn chỉnh."""
from __future__ import annotations

from ..core.resolver import resolve

ROLE_TAG = {"header": "header", "topbar": "header", "top-app-bar": "header", "sidebar": "nav", "navigation-rail": "nav", "tab-bar": "nav",
            "main": "main", "content": "main", "footer": "footer", "inspector": "aside", "aside": "aside", "toolbar": "div", "status-bar": "footer"}


def skeleton(entity, form_factor="desktop", platform="web", catalog=None) -> str:
    d = resolve(entity, platform, form_factor, None, catalog)
    regions = d.get("regions") or ["header", "main", "footer"]
    grid = d.get("grid") or {}
    areas = grid.get("areas") or None
    cols = grid.get("columns") or "1fr"
    rows = grid.get("rows") or "auto"
    css_areas = " ".join(f'"{a}"' for a in areas) if areas else " ".join(f'"{r}"' for r in regions)
    body = []
    for r in regions:
        tag = ROLE_TAG.get(r, "section")
        body.append(f'  <{tag} class="region region--{r}" style="grid-area:{r}" aria-label="{r}">{r}</{tag}>')
    return "\n".join([
        "<!doctype html>", '<html lang="vi">', "<head>", '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{entity.name} — skeleton ({form_factor})</title>", '<link rel="stylesheet" href="tokens.css">', "<style>",
        f"  body {{ margin:0; min-height:100dvh; display:grid; grid-template-columns:{cols}; grid-template-rows:{rows}; grid-template-areas:{css_areas};",
        "         background:var(--color-bg-default); color:var(--color-text-default); font-family:var(--font-family-sans); gap:var(--space-px, 1px); }",
        "  .region { padding:var(--space-4); background:var(--color-surface-default); border:1px dashed var(--color-border-default); }",
        "</style>", "</head>", "<body>", *body, "</body>", "</html>", ""])
