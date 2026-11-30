"""Kiểm toàn bộ cặp màu của mọi preset ở mọi theme (light, dark, high-contrast).

Rộng hơn `uid check contrast`: kiểm chữ trên mọi mặt nền (bg, subtle, surface, raised, overlay),
chữ trên nút, chữ trạng thái trên nền trạng thái, viền input, vòng focus, ranh giới nút,
và các luật dark mode của THM (không đen tuyền, không trắng tinh, độ cao sáng dần, nhấn không neon).
Chạy: python tools/audit_themes.py [--md docs/research/theme-audit.md]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_dataset import contrast, is_neon, oklab, oklch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXPORTS = ROOT / "tokens" / "exports"

TEXT = 4.5
UI = 3.0
SURFACES = ["color.bg.default", "color.bg.subtle", "color.surface.default", "color.surface.raised", "color.surface.overlay"]


def pairs(t, theme):
    hc = theme == "high-contrast"
    tgt = 7.0 if hc else TEXT
    out = []
    for s in SURFACES:
        if s not in t:
            continue
        out += [("color.text.default", s, tgt, "chữ chính"),
                ("color.text.muted", s, tgt if hc else TEXT, "chữ phụ"),
                ("color.text.link", s, tgt if hc else TEXT, "link"),
                ("color.border.strong", s, UI, "viền input"),
                ("color.focus.ring", s, UI, "vòng focus")]
    out += [("color.action.on-primary", "color.action.primary", tgt, "chữ trên nút chính"),
            ("color.action.on-primary", "color.action.primary-hover", tgt, "chữ trên nút chính (hover)"),
            ("color.action.on-secondary", "color.action.secondary", tgt, "chữ trên nút phụ"),
            ("color.action.on-danger", "color.action.danger", tgt, "chữ trên nút nguy hiểm"),
            (("color.action.primary-border" if "color.action.primary-border" in t else "color.action.primary"),
             "color.bg.default", UI, "ranh giới nút chính với nền")]
    for st in ("success", "warning", "danger", "info"):
        out.append((f"color.status.{st}-text", f"color.status.{st}-bg", tgt if hc else TEXT, f"chữ {st} trên nền {st}"))
        out.append((f"color.status.{st}", "color.bg.default", UI, f"icon/viền {st} trên nền"))
    out.append(("color.text.inverse", "color.bg.inverse", TEXT, "chữ đảo trên nền đảo"))
    return out


def dark_rules(t):
    issues = []
    bg = t.get("color.bg.default")
    txt = t.get("color.text.default")
    if bg and oklab(bg)[0] < 0.13:
        issues.append(f"nền {bg} gần đen tuyền (OKLab L {oklab(bg)[0]:.2f} < 0.13), nên dùng xám rất tối")
    if txt and txt.lower() in ("#ffffff", "#fff"):
        issues.append("chữ chính trắng tinh trên nền tối, nên giảm còn ~90% sáng")
    order = [t.get(k) for k in ("color.surface.sunken", "color.bg.default", "color.surface.default", "color.surface.raised") if t.get(k)]
    Ls = [oklab(c)[0] for c in order]
    if Ls != sorted(Ls):
        issues.append("độ cao chưa sáng dần: sunken ≤ bg ≤ surface ≤ raised")
    for k in ("color.action.primary", "color.text.link"):
        c = t.get(k)
        if c and is_neon(c):
            issues.append(f"{k} {c} là màu neon (OKLCH C {oklch(c)[1]:.2f})")
    return issues


def audit():
    rows, fails, notes = [], [], []
    for d in sorted(EXPORTS.iterdir()):
        f = d / "tokens.resolved.json"
        if not f.exists():
            continue
        res = json.loads(f.read_text(encoding="utf-8"))
        for theme, t in res.items():
            n_ok = n = 0
            for fg, bg, tgt, label in pairs(t, theme):
                if fg not in t or bg not in t:
                    continue
                c = contrast(t[fg], t[bg])
                n += 1
                if c + 1e-9 >= tgt:
                    n_ok += 1
                else:
                    fails.append((d.name, theme, label, fg, t[fg], bg, t[bg], c, tgt))
            if theme == "dark":
                for i in dark_rules(t):
                    notes.append((d.name, i))
            rows.append((d.name, theme, n_ok, n))
    return rows, fails, notes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--md")
    a = ap.parse_args(argv)
    rows, fails, notes = audit()
    total = sum(r[3] for r in rows)
    ok = sum(r[2] for r in rows)
    print(f"{ok}/{total} cặp đạt · {len(fails)} lỗi · {len(notes)} cảnh báo dark")
    for x in fails:
        print("FAIL", x[0], x[1], x[2], f"{x[4]} / {x[6]} = {x[7]:.2f} < {x[8]}")
    for x in notes:
        print("WARN", *x)
    if a.md:
        L = ["# Kiểm theme sáng/tối/tương phản cao", "", f"Sinh bởi `tools/audit_themes.py`. {ok}/{total} cặp đạt, {len(fails)} lỗi, {len(notes)} cảnh báo dark mode.", "",
             "| Preset | Theme | Đạt |", "|---|---|---|"] + [f"| {r[0]} | {r[1]} | {r[2]}/{r[3]} |" for r in rows]
        if fails:
            L += ["", "## Lỗi", ""] + [f"- {x[0]} · {x[1]} · {x[2]}: `{x[4]}` trên `{x[6]}` = {x[7]:.2f}:1 (cần {x[8]})" for x in fails]
        if notes:
            L += ["", "## Cảnh báo dark mode", ""] + [f"- {x[0]}: {x[1]}" for x in notes]
        Path(a.md).write_text("\n".join(L) + "\n", encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
