"""WCAG 2.x contrast cho token và màu bất kỳ."""
from __future__ import annotations

import re

from . import Issue

HEX = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def parse_color(c: str) -> tuple[float, float, float, float]:
    c = c.strip()
    if HEX.match(c):
        h = c[1:]
        if len(h) == 3:
            h = "".join(x * 2 for x in h)
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a
    m = re.match(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:[,\s/]+([\d.]+%?))?\s*\)", c)
    if m:
        a = m.group(4)
        alpha = 1.0 if a is None else (float(a[:-1]) / 100 if a.endswith("%") else float(a))
        return float(m.group(1)), float(m.group(2)), float(m.group(3)), alpha
    raise ValueError(f"không đọc được màu: {c}")


def composite(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def luminance(rgb) -> float:
    def ch(v):
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(fg: str, bg: str) -> float:
    b = parse_color(bg)
    if b[3] < 1:
        b = composite(b, (255, 255, 255, 1))
    f = composite(parse_color(fg), b)
    l1, l2 = sorted((luminance(f), luminance(b)), reverse=True)
    return round((l1 + 0.05) / (l2 + 0.05), 2)


# (foreground, background, tối thiểu AA). Theme high-contrast yêu cầu 7.0 cho chữ.
PAIRS = [
    ("color.text.default", "color.bg.default", 4.5, "text"),
    ("color.text.default", "color.surface.default", 4.5, "text"),
    ("color.text.default", "color.surface.raised", 4.5, "text"),
    ("color.text.muted", "color.bg.default", 4.5, "text"),
    ("color.text.muted", "color.surface.default", 4.5, "text"),
    ("color.text.muted", "color.surface.sunken", 4.5, "text"),
    ("color.text.muted", "color.surface.raised", 4.5, "text"),
    ("color.text.subtle", "color.bg.default", 4.5, "text"),
    ("color.text.subtle", "color.surface.default", 4.5, "text"),
    ("color.text.subtle", "color.surface.sunken", 4.5, "text"),
    ("color.text.subtle", "color.surface.raised", 4.5, "text"),
    ("color.text.link", "color.bg.default", 4.5, "text"),
    ("color.text.inverse", "color.bg.inverse", 4.5, "text"),
    ("color.action.on-primary", "color.action.primary", 4.5, "text"),
    ("color.action.on-primary", "color.action.primary-hover", 4.5, "text"),
    ("color.action.on-secondary", "color.action.secondary", 4.5, "text"),
    ("color.action.on-danger", "color.action.danger", 4.5, "text"),
    ("color.status.success-text", "color.status.success-bg", 4.5, "text"),
    ("color.status.warning-text", "color.status.warning-bg", 4.5, "text"),
    ("color.status.danger-text", "color.status.danger-bg", 4.5, "text"),
    ("color.status.info-text", "color.status.info-bg", 4.5, "text"),
    ("color.border.strong", "color.bg.default", 3.0, "ui"),
    ("color.focus.ring", "color.bg.default", 3.0, "ui"),
    ("color.focus.ring", "color.surface.default", 3.0, "ui"),
    ("color.status.danger", "color.surface.default", 3.0, "ui"),
    ("color.status.success", "color.surface.default", 3.0, "ui"),
] + [(f"color.data.{i}", "color.surface.default", 3.0, "ui") for i in range(1, 7)]


def check_theme(tokens: dict[str, dict], theme: str) -> tuple[list[dict], list[Issue]]:
    rows, issues = [], []
    for fg, bg, need, typ in PAIRS:
        if fg not in tokens or bg not in tokens:
            issues.append(Issue("error", "contrast.missing", f"tokens/{theme}", f"thiếu token {fg if fg not in tokens else bg}"))
            continue
        need2 = 7.0 if (theme == "high-contrast" and typ == "text") else (4.5 if theme == "high-contrast" and typ == "ui" else need)
        r = ratio(tokens[fg]["value"], tokens[bg]["value"])
        ok = r >= need2
        rows.append({"theme": theme, "fg": fg, "bg": bg, "ratio": r, "need": need2, "ok": ok})
        if not ok:
            issues.append(Issue("error", "contrast.fail", f"tokens/{theme}", f"{fg} trên {bg} = {r}:1 (< {need2}:1)"))
    return rows, issues


def check_tokens(p, preset=None) -> tuple[list[dict], list[Issue]]:
    from ..build.tokens_export import THEMES, resolved
    rows, issues = [], []
    for th in THEMES:
        r, i = check_theme(resolved(p, th, preset), th + (f"+{preset}" if preset else ""))
        rows += r
        issues += i
    return rows, issues
