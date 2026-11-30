"""Prompt cho generator ảnh/UI bên ngoài (Midjourney, v0, Lovable, Bolt…) từ brief."""
from __future__ import annotations


def _names(ids, catalog):
    return ", ".join(catalog.get(i).name for i in ids if catalog.get(i))


def image_prompt(brief: dict, catalog) -> str:
    f = brief["facets"]
    sty = catalog.get(f["style"]) if f.get("style") else None
    traits = (sty.data.get("visual_traits") if sty else {}) or {}
    device = {"phone": "iPhone-size mobile screen" if f.get("platform") == "ios" else "Android phone screen", "tablet": "tablet screen",
              "desktop": "desktop browser window 1440px"}.get(f.get("form_factor") or "desktop", "screen")
    return (f"UI design of a {brief['purpose']} for {f.get('industry') or 'a product'}, {device}, "
            f"layout: {catalog.get(brief['layout']).name if brief.get('layout') and catalog.get(brief['layout']) else 'clean'}, "
            f"showing {_names(brief['components'][:5], catalog)}. Style: {sty.name if sty else 'modern minimal'}"
            + (f" — {traits.get('color','')}; {traits.get('surface','')}; radius {traits.get('radius','')}; type {traits.get('typography','')}" if traits else "")
            + ". Realistic product content, clear hierarchy, single primary action, accessible contrast, no real brand logos, no lorem ipsum. --ar "
            + ("9:19" if f.get("form_factor") == "phone" else "4:3" if f.get("form_factor") == "tablet" else "16:10"))


def builder_prompt(brief: dict, catalog) -> str:
    f = brief["facets"]
    L = [f"Build a {brief['purpose']} ({f.get('surface') or 'web-app'}, {f.get('platform') or 'web'}, {f.get('form_factor') or 'responsive'}).", "",
         "Layout: " + (catalog.get(brief["layout"]).data.get("summary", "") if brief.get("layout") and catalog.get(brief["layout"]) else "—"),
         "Regions: " + ", ".join(brief.get("layout_regions") or []), "",
         "Components: " + _names(brief["components"], catalog), "Patterns: " + _names(brief["patterns"], catalog), "",
         "Rules:", "- Use design tokens as CSS variables only (no raw hex/px in components).",
         "- Every interactive element has hover, focus-visible, pressed, disabled; every data view has loading, empty, error states.",
         "- WCAG 2.2 AA: 4.5:1 text contrast, visible focus ring, targets ≥ 24px (44px on touch), labels on all inputs.",
         "- Respect prefers-reduced-motion; motion durations 150–300ms for UI feedback.",
         "- Exactly one primary CTA per view. No copied logos or brand assets."]
    L += [f"- {m}" for m in brief.get("platform_must_follow", [])[:6]]
    if brief.get("industry_forbidden"):
        L += [f"- Avoid: {x}" for x in brief["industry_forbidden"][:4]]
    return "\n".join(L) + "\n"
