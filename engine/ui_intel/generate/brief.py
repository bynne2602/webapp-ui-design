"""uid brief: facet + mục đích → design brief chuẩn (theo skill/references/output-contract.md)."""
from __future__ import annotations

from ..core.resolver import resolve
from ..retrieval.hybrid import search

PURPOSE_LAYOUT = {
    "landing": "lay.landing-page", "marketing": "lay.landing-page", "dashboard": "lay.saas-dashboard", "admin": "lay.admin-panel",
    "editor": "lay.desktop-editor", "blog": "lay.blog-article", "article": "lay.blog-article", "portfolio": "lay.portfolio",
    "product": "lay.product-detail", "feed": "lay.feed", "inbox": "lay.master-detail", "mail": "lay.master-detail",
    "ide": "lay.ide-like", "settings": "lay.master-detail",
    "trang đích": "lay.landing-page", "quản lý": "lay.admin-panel", "bài viết": "lay.blog-article", "sản phẩm": "lay.product-detail",
    "bảng tin": "lay.feed", "hộp thư": "lay.master-detail", "cài đặt": "lay.master-detail", "soạn thảo": "lay.desktop-editor",
}
OVERVIEW = ("tổng quan", "overview", "trang chủ", "home", "kpi", "dashboard", "thống kê")
WEBSITE_HINT = ("landing", "trang đích", "marketing", "blog", "bài viết", "portfolio")
STYLE_PRESET = {"sty.minimal": "minimal", "sty.glassmorphism": "glass", "sty.neo-brutalism": "brutalist", "sty.swiss": "minimal",
                "sty.editorial": "minimal", "sty.bento": "minimal", "sty.aurora-gradient": "glass"}


def build_brief(catalog, taxonomy, paths, refs, purpose: str, platform=None, form_factor=None, industry=None, style=None,
                surface=None) -> dict:
    facets = dict(platform=platform, form_factor=form_factor, industry=industry)
    q = purpose
    low = purpose.lower()
    inferred = []
    if not surface and platform:
        if platform == "web":
            surface = "website" if any(k in low for k in WEBSITE_HINT) else "web-app"
        else:
            surface = {"ios": "native-app", "android": "native-app"}.get(platform, "desktop-app")
        inferred.append(f"surface = {surface} (suy từ platform)")
    layout_id = next((v for k, v in PURPOSE_LAYOUT.items() if k in low), None)
    if not layout_id and any(k in low for k in OVERVIEW):
        layout_id = "lay.feed" if form_factor == "phone" else "lay.saas-dashboard"
    if not layout_id:
        hits = search(q, catalog, taxonomy, paths, refs, kind="layout", limit=1, **facets)
        layout_id = hits[0].id if hits else None
    comps = [h.id for h in search(q, catalog, taxonomy, paths, refs, kind="component", limit=6, **facets)]
    if any(k in low for k in OVERVIEW) and "cmp.stat-tile" not in comps:
        comps.insert(0, "cmp.stat-tile")
    ph = search(q, catalog, taxonomy, paths, refs, kind="pattern", limit=4, **facets)
    top = ph[0].score if ph else 0
    pats = [h.id for h in ph if h.score >= 0.5 * top][:3]  # bỏ pattern khớp yếu
    sty = None
    if style:
        sid = style if style.startswith("sty.") else "sty." + (taxonomy.normalize_facet("styles", style) or style)
        sty = catalog.get(sid)
    plt = None
    if platform:
        plat_map = {"ios": "plt.ios-hig", "android": "plt.android-material3", "windows": "plt.windows-fluent", "macos": "plt.macos", "web": "plt.web", "linux": "plt.web"}
        plt = catalog.get(plat_map.get(platform, ""))
        if platform == "ios" and form_factor == "tablet":
            plt = catalog.get("plt.ipados") or plt
    ind = catalog.get(f"ind.{industry}") if industry else None
    lay = catalog.get(layout_id) if layout_id else None
    must = list((plt.data.get("must_follow") if plt else []) or [])
    if ind:
        pats = list(dict.fromkeys([*pats, *(ind.data.get("must_have_patterns") or [])]))
    anti: list[str] = []
    for eid in [layout_id, *comps, *pats, sty.id if sty else None]:
        e = catalog.get(eid) if eid else None
        if e:
            anti.extend(e.data.get("anti_patterns") or [])
    anti = list(dict.fromkeys(anti))[:8]
    resolved_layout = resolve(lay, platform, form_factor, industry, catalog) if lay else None
    motion = [h.id for h in search("transition feedback " + q, catalog, taxonomy, paths, refs, kind="motion", limit=3, **facets)]
    return {
        "purpose": purpose,
        "facets": {"surface": surface, "platform": platform, "form_factor": form_factor, "industry": industry, "style": sty.id if sty else style},
        "layout": layout_id,
        "layout_regions": (resolved_layout or {}).get("regions"),
        "layout_grid": (resolved_layout or {}).get("grid"),
        "components": comps,
        "patterns": pats,
        "motion": motion,
        "platform": plt.id if plt else None,
        "platform_must_follow": must,
        "industry": ind.id if ind else None,
        "industry_trust_signals": (ind.data.get("trust_signals") if ind else []) or [],
        "industry_forbidden": (ind.data.get("forbidden") if ind else []) or [],
        "token_preset": (STYLE_PRESET.get(sty.id) if sty and sty.id in STYLE_PRESET and STYLE_PRESET[sty.id] != "minimal" else None)
                        or ("fintech-trust" if industry == "fintech" else "minimal"),
        "anti_patterns": anti,
        "states_required": ["default", "hover/pressed", "focus-visible", "disabled", "loading", "empty", "error", "success"],
        "a11y_floor": "a11y.wcag-22-aa",
        "assumptions": [*inferred, *(f"{k} chưa chỉ định" for k, v in facets.items() if not v)],
    }


def brief_markdown(b: dict, catalog) -> str:
    def name(i):
        e = catalog.get(i)
        return f"`{i}` {e.name}" if e else f"`{i}`"
    f = b["facets"]
    L = [f"# Design brief — {b['purpose']}", "", "## 1. Context (5 facet)", "",
         f"| surface | platform | form factor | industry | style |", "|---|---|---|---|---|",
         f"| {f['surface'] or '?'} | {f['platform'] or '?'} | {f['form_factor'] or '?'} | {f['industry'] or '?'} | {f['style'] or '?'} |", ""]
    if b["assumptions"]:
        L += ["Giả định: " + "; ".join(b["assumptions"]), ""]
    L += ["## 2. Entity dùng", "", f"- Layout: {name(b['layout']) if b['layout'] else '—'}"]
    if b.get("layout_regions"):
        L.append(f"  - regions: {', '.join(b['layout_regions'])}")
    L += [f"- Component: " + ", ".join(name(i) for i in b["components"]),
          f"- Pattern: " + ", ".join(name(i) for i in b["patterns"]),
          f"- Motion: " + ", ".join(name(i) for i in b["motion"]),
          f"- Platform: {name(b['platform']) if b['platform'] else '—'}",
          f"- Industry: {name(b['industry']) if b['industry'] else '—'}", "",
          "## 3. Luật bắt buộc", ""]
    L += [f"- {m}" for m in b["platform_must_follow"]] or ["- (không có platform cụ thể: dùng plt.web)"]
    if b["industry_trust_signals"]:
        L += ["", "Tín hiệu tin cậy của ngành: " + "; ".join(b["industry_trust_signals"])]
    if b["industry_forbidden"]:
        L += ["", "Ngành cấm: " + "; ".join(b["industry_forbidden"])]
    L += ["", "## 4. Tokens", "", f"- Preset: `tokens/presets/{b['token_preset']}.tokens.json` → `uid tokens export --to css --preset {b['token_preset']}`",
          "- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.", "",
          "## 5. States phải có", "", ", ".join(b["states_required"]), "",
          "## 6. Tránh", ""]
    L += [f"- {name(a)}" for a in b["anti_patterns"]] or ["- —"]
    L += ["", "## 7. Checklist nghiệm thu", "", "- [ ] Đúng quy ước nền tảng (mục 3)", "- [ ] Chỉ dùng token", "- [ ] Đủ states (mục 5) kể cả empty/error/loading",
          "- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label", "- [ ] Responsive theo form factor", "- [ ] Tôn trọng prefers-reduced-motion",
          "- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác", ""]
    return "\n".join(L)
