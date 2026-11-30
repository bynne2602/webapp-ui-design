"""uid analyze url|html: trích font, màu, cỡ chữ, spacing, landmark và đoán component từ HTML/CSS.

Chế độ tĩnh (mặc định): đọc HTML + <style> + file CSS cùng thư mục (không chạy JS).
Chế độ --render: dùng Playwright đọc computed style thật (cần playwright).
"""
from __future__ import annotations

import re
import urllib.request
from collections import Counter
from pathlib import Path

from ..validate.ux_rules import parse

COLOR = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|rgba?\([^)]*\)")
FONT = re.compile(r"font-family\s*:\s*([^;}{]+)")
SIZE = re.compile(r"font-size\s*:\s*([0-9.]+(?:px|rem|em)|clamp\([^;]+\))")
SPACE = re.compile(r"(?:margin|padding|gap)[a-z-]*\s*:\s*([^;}{]+)")
RADIUS = re.compile(r"border-radius\s*:\s*([^;}{]+)")

COMPONENT_HINTS = [
    ("nav", None, "cmp.top-app-bar"), ("aside", None, "cmp.sidebar"), ("table", None, "cmp.data-table"),
    ("dialog", None, "cmp.dialog"), ("form", None, "ptn.form-validation"), ("details", None, "cmp.accordion"),
    ("select", None, "cmp.select"), ("progress", None, "cmp.progress"), ("video", None, "cmp.video-player"),
    ("input", {"type": "checkbox"}, "cmp.checkbox"), ("input", {"type": "range"}, "cmp.slider"),
    ("input", {"type": "search"}, "cmp.search-field"), ("input", {"type": "date"}, "cmp.date-picker"),
    ("input", {"type": "text"}, "cmp.text-field"), ("input", {"type": "email"}, "cmp.text-field"),
    ("button", None, "cmp.button"), ("img", None, "cmp.image"),
]
ROLE_HINTS = {"tablist": "cmp.tabs", "tab": "cmp.tabs", "switch": "cmp.switch", "dialog": "cmp.dialog", "alert": "cmp.banner",
              "status": "cmp.toast", "navigation": "cmp.top-app-bar", "progressbar": "cmp.progress", "tooltip": "cmp.tooltip",
              "menu": "cmp.popover", "grid": "cmp.data-table", "search": "cmp.search-field"}
CLASS_HINTS = [(r"breadcrumb", "cmp.breadcrumb"), (r"pagination|pager", "cmp.pagination"), (r"card", "cmp.card"),
               (r"badge|chip|pill", "cmp.badge"), (r"toast|snackbar", "cmp.toast"), (r"skeleton", "cmp.skeleton"),
               (r"avatar", "cmp.avatar"), (r"carousel|slider|swiper", "cmp.carousel"), (r"tooltip", "cmp.tooltip"),
               (r"drawer|offcanvas", "cmp.drawer"), (r"modal", "cmp.dialog"), (r"hero", "lay.landing-page"),
               (r"pricing", "ptn.pricing"), (r"bento", "sty.bento"), (r"glass|backdrop", "sty.glassmorphism"),
               (r"timeline", "cmp.timeline"), (r"stat|kpi|metric", "cmp.stat-tile"), (r"chart|graph", "cmp.chart"),
               (r"tab-bar|bottom-nav", "cmp.tab-bar"), (r"accordion|faq", "cmp.accordion"), (r"marquee", "mot.scroll-reveal")]


def fetch(target: str) -> tuple[str, str]:
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(target, headers={"User-Agent": "ui-intel/0.1 (+design analysis)"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", errors="ignore"), ""
    p = Path(target)
    html = p.read_text(encoding="utf-8", errors="ignore")
    css = ""
    for m in re.finditer(r'<link[^>]+href="([^"]+\.css)"', html):
        f = (p.parent / m.group(1)).resolve()
        if f.exists():
            css += f.read_text(encoding="utf-8", errors="ignore")
    return html, css


def analyze_html(html: str, extra_css: str = "") -> dict:
    t = parse(html)
    css = "\n".join(t.styles) + "\n" + extra_css + "\n" + " ".join(n.attrs.get("style", "") for n in t.nodes)
    colors = Counter(c.lower() for c in COLOR.findall(css))
    fonts = Counter(f.strip().split(",")[0].strip().strip("'\"") for f in FONT.findall(css))
    sizes = Counter(SIZE.findall(css))
    spaces = Counter(v.strip() for m in SPACE.findall(css) for v in m.split() if re.match(r"^[0-9.]+(px|rem)$", v.strip()))
    radii = Counter(r.strip() for r in RADIUS.findall(css))
    found: Counter = Counter()
    for n in t.nodes:
        for tag, attrs, eid in COMPONENT_HINTS:
            if n.tag == tag and (attrs is None or all(n.attrs.get(k) == v for k, v in attrs.items())):
                found[eid] += 1
                break
        role = n.attrs.get("role")
        if role in ROLE_HINTS:
            found[ROLE_HINTS[role]] += 1
        cls = n.attrs.get("class", "")
        for pat, eid in CLASS_HINTS:
            if re.search(pat, cls, re.I):
                found[eid] += 1
    landmarks = Counter(n.tag for n in t.nodes if n.tag in ("header", "nav", "main", "aside", "footer", "section"))
    return {
        "title": next((n.all_text()[:80] for n in t.nodes if n.tag == "title"), ""),
        "lang": next((n.attrs.get("lang") for n in t.nodes if n.tag == "html"), None),
        "fonts": fonts.most_common(6), "colors": colors.most_common(12), "font_sizes": sizes.most_common(10),
        "spacing": spaces.most_common(10), "radius": radii.most_common(6), "landmarks": dict(landmarks),
        "entities": [eid for eid, _ in found.most_common(20)],
        "css_vars": len(re.findall(r"--[a-z0-9-]+\s*:", css)),
        "reduced_motion": "prefers-reduced-motion" in css,
        "dark_mode": "prefers-color-scheme" in css or "data-theme" in html,
    }


def analyze(target: str) -> dict:
    html, css = fetch(target)
    r = analyze_html(html, css)
    r["target"] = target
    return r
