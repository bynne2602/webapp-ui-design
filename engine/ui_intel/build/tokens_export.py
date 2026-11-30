"""DTCG tokens → CSS variables, Tailwind, SwiftUI, Compose, Flutter, Figma (Tokens Studio JSON).

Nguồn: tokens/primitives/*.tokens.json + tokens/semantic/<theme>.tokens.json
       + tokens/component/*.tokens.json (+ tùy chọn tokens/presets/<preset>.tokens.json)
"""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from ..config import Paths

REF = re.compile(r"^\{([a-z0-9.-]+)\}$")
THEMES = ("light", "dark", "high-contrast")
TARGETS = ("css", "tailwind", "swiftui", "compose", "flutter", "figma", "json")
VENDOR = "dev.uid"


class TokenError(ValueError):
    pass


# ---------------------------------------------------------------- load / merge
def _merge(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict) and "$value" not in v:
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_tree(p: Paths, theme: str = "light", preset: str | None = None) -> dict:
    tree: dict = {}
    for f in sorted((p.tokens / "primitives").glob("*.tokens.json")):
        tree = _merge(tree, _read(f))
    sem = p.tokens / "semantic" / f"{theme}.tokens.json"
    if not sem.exists():
        raise TokenError(f"không có theme {theme}")
    if theme != "light":  # theme khác kế thừa light rồi ghi đè
        tree = _merge(tree, _read(p.tokens / "semantic" / "light.tokens.json"))
    tree = _merge(tree, _read(sem))
    for f in sorted((p.tokens / "component").glob("*.tokens.json")) if (p.tokens / "component").exists() else []:
        tree = _merge(tree, _read(f))
    if preset:
        pf = p.tokens / "presets" / f"{preset}.tokens.json"
        if not pf.exists():
            raise TokenError(f"không có preset {preset}")
        pr = _read(pf)
        themed = (pr.get("$extensions", {}).get(VENDOR, {}) or {}).get("themes", {})
        base = {k: v for k, v in pr.items() if not k.startswith("$")}
        if theme != "light":
            # màu của preset là màu sáng: không để rò sang theme tối/tương phản cao.
            # Theme khác chỉ lấy màu từ semantic của theme đó + phần ghi đè riêng của preset.
            base = {k: v for k, v in base.items() if k != "color"}
        tree = _merge(tree, base)
        if theme in themed:
            tree = _merge(tree, themed[theme])
    return tree


def flatten(tree: dict, prefix: str = "", inherited_type: str | None = None) -> dict[str, dict]:
    out: dict[str, dict] = {}
    gtype = tree.get("$type", inherited_type)
    for k, v in tree.items():
        if k.startswith("$") or not isinstance(v, dict):
            continue
        path = f"{prefix}.{k}" if prefix else k
        if "$value" in v:
            out[path] = {"value": v["$value"], "type": v.get("$type", gtype), "description": v.get("$description", "")}
        else:
            out.update(flatten(v, path, gtype))
    return out


def resolve_all(flat: dict[str, dict]) -> dict[str, dict]:
    res: dict[str, dict] = {}

    def get(path: str, stack: tuple = ()) -> Any:
        if path in stack:
            raise TokenError("vòng tham chiếu: " + " → ".join((*stack, path)))
        if path not in flat:
            raise TokenError(f"tham chiếu tới token không tồn tại: {{{path}}} (từ {stack[-1] if stack else '?'})")
        v = flat[path]["value"]
        return deref(v, (*stack, path))

    def deref(v, stack):
        if isinstance(v, str):
            m = REF.match(v)
            if m:
                return get(m.group(1), stack)
            return v
        if isinstance(v, dict):
            return {k: deref(x, stack) for k, x in v.items()}
        if isinstance(v, list):
            return [deref(x, stack) for x in v]
        return v

    for path, t in flat.items():
        res[path] = {**t, "value": get(path), "alias": REF.match(t["value"]).group(1) if isinstance(t["value"], str) and REF.match(t["value"]) else None}
    return res


def resolved(p: Paths, theme="light", preset=None) -> dict[str, dict]:
    return resolve_all(flatten(load_tree(p, theme, preset)))


# ---------------------------------------------------------------- value helpers
def dim(v) -> str:
    if isinstance(v, dict) and "value" in v:
        return f"{v['value']}{v.get('unit', 'px')}"
    return str(v)


def dim_num(v) -> float:
    s = dim(v)
    m = re.match(r"^(-?[\d.]+)(px|rem)?$", s)
    if not m:
        return 0.0
    n = float(m.group(1))
    return n * 16 if m.group(2) == "rem" else n


def dur_ms(v) -> int:
    if isinstance(v, dict):
        return int(v["value"] * (1000 if v.get("unit") == "s" else 1))
    s = str(v)
    return int(float(s[:-2])) if s.endswith("ms") else int(float(s.rstrip("s")) * 1000)


def css_value(t: dict) -> str:
    v, ty = t["value"], t["type"]
    if ty == "cubicBezier":
        return f"cubic-bezier({', '.join(str(x) for x in v)})"
    if ty == "duration":
        return f"{dur_ms(v)}ms"
    if ty == "dimension":
        return dim(v)
    if ty == "fontFamily":
        fams = v if isinstance(v, list) else [v]
        return ", ".join(f'"{f}"' if " " in f and not f.startswith('"') else f for f in fams)
    if ty == "shadow":
        items = v if isinstance(v, list) else [v]
        return ", ".join(f"{'inset ' if s.get('inset') else ''}{dim(s['offsetX'])} {dim(s['offsetY'])} {dim(s['blur'])} {dim(s.get('spread', '0px'))} {s['color']}" for s in items)
    return str(v)


def var_name(path: str) -> str:
    return "--" + path.replace(".", "-")


def ident(path: str) -> str:
    """camelCase hợp lệ cho Swift/Kotlin/Dart: '2xl' → 'xl2', 's-px' → 'sPx'."""
    c = camel(path)
    m = re.match(r"^(\d+)([A-Za-z_].*)$", c)
    if m:
        c = m.group(2)[:1].lower() + m.group(2)[1:] + m.group(1)
    return c


def is_num(v) -> bool:
    return re.match(r"^-?[\d.]+(px|rem)?$", dim(v)) is not None


def camel(path: str) -> str:
    parts = re.split(r"[.-]", path)
    return parts[0] + "".join(x[:1].upper() + x[1:] for x in parts[1:])


def hex_to_argb(h: str) -> str:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    a = "FF"
    if len(h) == 8:
        h, a = h[:6], h[6:]
    return f"0x{a.upper()}{h.upper()}"


def hex_rgba(h: str) -> tuple[float, float, float, float]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a


SEMANTIC_PREFIXES = ("color.bg", "color.surface", "color.text", "color.border", "color.action", "color.status", "color.focus", "color.overlay", "color.data", "color.finance")


def is_semantic(path: str) -> bool:
    return path.startswith(SEMANTIC_PREFIXES)


# ---------------------------------------------------------------- exporters
def export_css(themes: dict[str, dict]) -> str:
    light = themes["light"]
    lines = ["/* SINH TỰ ĐỘNG bởi `uid tokens export --to css` — đừng sửa tay. */", ":root {"]
    for path, t in light.items():
        lines.append(f"  {var_name(path)}: {css_value(t)};")
    lines.append("}")

    def theme_block(selector: str, th: dict) -> list[str]:
        out = [f"{selector} {{"]
        for path, t in th.items():
            if css_value(t) != css_value(light.get(path, {"value": None, "type": t["type"]})) if path in light else True:
                out.append(f"  {var_name(path)}: {css_value(t)};")
        out.append("}")
        return out

    if "dark" in themes:
        lines += [""] + theme_block('[data-theme="dark"]', themes["dark"])
        lines += ["", "@media (prefers-color-scheme: dark) {"] + ["  " + l for l in theme_block(":root:not([data-theme])", themes["dark"])] + ["}"]
    if "high-contrast" in themes:
        lines += [""] + theme_block('[data-theme="high-contrast"]', themes["high-contrast"])
        lines += ["", "@media (prefers-contrast: more) {"] + ["  " + l for l in theme_block(":root:not([data-theme])", themes["high-contrast"])] + ["}"]
    lines += ["", "@media (prefers-reduced-motion: reduce) {", "  :root {"]
    for path, t in light.items():
        if t["type"] == "duration":
            lines.append(f"    {var_name(path)}: 0ms;")
    lines += ["  }", "}", ""]
    return "\n".join(lines)


def export_tailwind(themes: dict[str, dict]) -> str:
    light = themes["light"]
    colors: dict = {}
    for path, t in light.items():
        if t["type"] == "color" and is_semantic(path):
            node = colors
            parts = path.split(".")[1:]
            for k in parts[:-1]:
                node = node.setdefault(k, {})
                if not isinstance(node, dict):
                    break
            else:
                node[parts[-1]] = f"var({var_name(path)})"
    def group(prefix, conv=lambda p, t: f"var({var_name(p)})"):
        return {p[len(prefix) + 1:].replace(".", "-"): conv(p, t) for p, t in light.items() if p.startswith(prefix + ".")}
    cfg = {
        "colors": colors,
        "spacing": group("space"),
        "borderRadius": group("radius"),
        "fontFamily": {k: [f"var({var_name('font.family.' + k)})"] for k in [p.split(".")[-1] for p in light if p.startswith("font.family.")]},
        "fontSize": group("font.size"),
        "fontWeight": group("font.weight"),
        "boxShadow": group("shadow"),
        "transitionDuration": group("motion.duration"),
        "transitionTimingFunction": group("motion.easing"),
    }
    body = json.dumps(cfg, indent=2)
    return ("// SINH TỰ ĐỘNG bởi `uid tokens export --to tailwind` — đừng sửa tay.\n"
            "// Dùng cùng tokens.css (biến CSS). Tailwind v3: module.exports = { theme: { extend: require('./tailwind.tokens.cjs') } }\n"
            "// Tailwind v4: xem tailwind.theme.css.\n"
            f"module.exports = {body};\n")


def export_tailwind_v4(themes: dict[str, dict]) -> str:
    light = themes["light"]
    out = ["/* SINH TỰ ĐỘNG — Tailwind v4 @theme, map tới biến của tokens.css */", "@theme inline {"]
    for path, t in light.items():
        if t["type"] == "color" and is_semantic(path):
            out.append(f"  --color-{path[6:].replace('.', '-')}: var({var_name(path)});")
        elif path.startswith("space."):
            out.append(f"  --spacing-{path[6:].replace('.', '-')}: var({var_name(path)});")
        elif path.startswith("radius."):
            out.append(f"  --radius-{path[7:].replace('.', '-')}: var({var_name(path)});")
    out += ["}", ""]
    return "\n".join(out)


def export_swiftui(themes: dict[str, dict]) -> str:
    light, dark = themes["light"], themes.get("dark", themes["light"])
    L = ["// SINH TỰ ĐỘNG bởi `uid tokens export --to swiftui` — đừng sửa tay.", "import SwiftUI", "#if canImport(UIKit)", "import UIKit", "#endif", "",
         "private extension Color {",
         "    static func uid(light: (Double, Double, Double, Double), dark: (Double, Double, Double, Double)) -> Color {",
         "        #if canImport(UIKit)",
         "        return Color(UIColor { trait in",
         "            let c = trait.userInterfaceStyle == .dark ? dark : light",
         "            return UIColor(red: c.0, green: c.1, blue: c.2, alpha: c.3)",
         "        })",
         "        #else",
         "        return Color(red: light.0, green: light.1, blue: light.2, opacity: light.3)",
         "        #endif",
         "    }",
         "}", "", "public enum UIDColor {"]
    for path, t in light.items():
        if t["type"] == "color" and is_semantic(path):
            l = hex_rgba(t["value"]); d = hex_rgba(dark.get(path, t)["value"])
            fmt = lambda c: "(" + ", ".join(f"{x:.3f}" for x in c) + ")"
            L.append(f"    public static let {ident(path[6:])} = Color.uid(light: {fmt(l)}, dark: {fmt(d)})")
    L += ["}", "", "public enum UIDSpace {"]
    for path, t in light.items():
        if path.startswith("space.") and is_num(t["value"]):
            L.append(f"    public static let {ident('s-' + path[6:])}: CGFloat = {dim_num(t['value']):g}")
    L += ["}", "", "public enum UIDRadius {"]
    for path, t in light.items():
        if path.startswith("radius.") and is_num(t["value"]):
            L.append(f"    public static let {ident(path[7:])}: CGFloat = {dim_num(t['value']):g}")
    L += ["}", "", "public enum UIDMotion {"]
    for path, t in light.items():
        if path.startswith("motion.duration."):
            L.append(f"    public static let {ident(path[16:])}: Double = {dur_ms(t['value']) / 1000:g}")
    for path, t in light.items():
        if path.startswith("motion.easing.") and t["type"] == "cubicBezier":
            a, b, c, d = t["value"]
            L.append(f"    public static func {ident(path[14:])}(_ duration: Double) -> Animation {{ .timingCurve({a}, {b}, {c}, {d}, duration: duration) }}")
    L += ["}", ""]
    return "\n".join(L)


COMPOSE_ROLES = {
    "primary": "color.action.primary", "onPrimary": "color.action.on-primary",
    "secondary": "color.action.secondary", "onSecondary": "color.action.on-secondary",
    "background": "color.bg.default", "onBackground": "color.text.default",
    "surface": "color.surface.default", "onSurface": "color.text.default",
    "surfaceVariant": "color.surface.raised", "onSurfaceVariant": "color.text.muted",
    "outline": "color.border.default", "error": "color.status.danger", "onError": "color.action.on-primary",
}


def export_compose(themes: dict[str, dict]) -> str:
    L = ["// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.", "package dev.uid.tokens", "",
         "import androidx.compose.material3.darkColorScheme", "import androidx.compose.material3.lightColorScheme",
         "import androidx.compose.ui.graphics.Color", "import androidx.compose.ui.unit.dp", ""]
    for th, fn in (("light", "lightColorScheme"), ("dark", "darkColorScheme")):
        t = themes.get(th, themes["light"])
        L.append(f"val Uid{th.capitalize()}Colors = {fn}(")
        L += [f"    {role} = Color({hex_to_argb(t[path]['value'])})," for role, path in COMPOSE_ROLES.items() if path in t]
        L.append(")")
        L.append("")
    light = themes["light"]
    dark = themes.get("dark", light)
    # toàn bộ màu semantic (vd status.*, finance.* của preset) — chọn theo isSystemInDarkTheme()
    L += ["/** Màu semantic đầy đủ. Dùng: `val c = if (isSystemInDarkTheme()) UidColor.Dark else UidColor.Light` */",
          "class UidColorSet(", *[f"    val {ident(p[6:])}: Color," for p in light if p.startswith("color.") and is_semantic(p)], ")", "",
          "object UidColor {"]
    for th, src in (("Light", light), ("Dark", dark)):
        L.append(f"    val {th} = UidColorSet(")
        L += [f"        {ident(p[6:])} = Color({hex_to_argb(src.get(p, light[p])['value'])})," for p in light if p.startswith("color.") and is_semantic(p)]
        L.append("    )")
    L += ["}", ""]
    L.append("object UidSpace {")
    L += [f"    val {ident('s-' + p[6:])} = {dim_num(t['value']):g}.dp" for p, t in light.items() if p.startswith("space.") and is_num(t["value"])]
    L += ["}", "", "object UidRadius {"]
    L += [f"    val {ident(p[7:])} = {dim_num(t['value']):g}.dp" for p, t in light.items() if p.startswith("radius.") and is_num(t["value"])]
    L += ["}", "", "object UidMotion {"]
    L += [f"    const val {ident(p[16:])}Ms = {dur_ms(t['value'])}" for p, t in light.items() if p.startswith("motion.duration.")]
    L += ["}", ""]
    return "\n".join(L)


def export_flutter(themes: dict[str, dict]) -> str:
    roles = {"primary": "color.action.primary", "onPrimary": "color.action.on-primary", "secondary": "color.action.secondary",
             "onSecondary": "color.action.on-secondary", "surface": "color.surface.default", "onSurface": "color.text.default",
             "error": "color.status.danger", "onError": "color.action.on-primary", "outline": "color.border.default"}
    L = ["// SINH TỰ ĐỘNG bởi `uid tokens export --to flutter` — đừng sửa tay.", "import 'package:flutter/material.dart';", "",
         "class UidTheme {", "  UidTheme._();"]
    for th, bright in (("light", "Brightness.light"), ("dark", "Brightness.dark")):
        t = themes.get(th, themes["light"])
        L.append(f"  static final ColorScheme {th}Scheme = ColorScheme(")
        L.append(f"    brightness: {bright},")
        L += [f"    {r}: const Color({hex_to_argb(t[p]['value'])})," for r, p in roles.items() if p in t]
        L.append("  );")
        L.append(f"  static ThemeData get {th} => ThemeData(useMaterial3: true, colorScheme: {th}Scheme, "
                 f"scaffoldBackgroundColor: const Color({hex_to_argb(t['color.bg.default']['value'])}));")
    light = themes["light"]
    L += ["}", "", "class UidSpace {", "  UidSpace._();"]
    L += [f"  static const double {ident('s-' + p[6:])} = {dim_num(t['value']):g};" for p, t in light.items() if p.startswith("space.") and is_num(t["value"])]
    L += ["}", "", "class UidRadius {", "  UidRadius._();"]
    L += [f"  static const double {ident(p[7:])} = {dim_num(t['value']):g};" for p, t in light.items() if p.startswith("radius.") and is_num(t["value"])]
    L += ["}", "", "class UidMotion {", "  UidMotion._();"]
    L += [f"  static const Duration {ident(p[16:])} = Duration(milliseconds: {dur_ms(t['value'])});" for p, t in light.items() if p.startswith("motion.duration.")]
    L += ["}", ""]
    return "\n".join(L)


def export_figma(raw_themes: dict[str, dict]) -> str:
    """Tokens Studio: một set cho mỗi theme, giữ alias {a.b} để Figma Variables liên kết."""
    out = {}
    for th, flat in raw_themes.items():
        s = {}
        for path, t in flat.items():
            node = s
            parts = path.split(".")
            for k in parts[:-1]:
                node = node.setdefault(k, {})
            node[parts[-1]] = {"value": t["value"] if not isinstance(t["value"], (dict, list)) or t["type"] != "dimension" else dim(t["value"]),
                               "type": t["type"]}
        out[th] = s
    out["$themes"] = [{"name": th, "selectedTokenSets": {th: "enabled"}} for th in raw_themes]
    return json.dumps(out, ensure_ascii=False, indent=2) + "\n"


FILES = {
    "css": "tokens.css", "tailwind": "tailwind.tokens.cjs", "swiftui": "UIDTokens.swift",
    "compose": "UidTokens.kt", "flutter": "uid_tokens.dart", "figma": "figma.tokens.json", "json": "tokens.resolved.json",
}


def export(p: Paths, targets=TARGETS, out_dir: Path | None = None, preset: str | None = None) -> list[Path]:
    themes = {th: resolved(p, th, preset) for th in THEMES}
    raw = {th: flatten(load_tree(p, th, preset)) for th in THEMES}
    out_dir = out_dir or (p.tokens / "exports" / (preset or "default"))
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for tgt in targets:
        if tgt == "css":
            content = export_css(themes)
        elif tgt == "tailwind":
            content = export_tailwind(themes)
            (out_dir / "tailwind.theme.css").write_text(export_tailwind_v4(themes), encoding="utf-8")
            written.append(out_dir / "tailwind.theme.css")
        elif tgt == "swiftui":
            content = export_swiftui(themes)
        elif tgt == "compose":
            content = export_compose(themes)
        elif tgt == "flutter":
            content = export_flutter(themes)
        elif tgt == "figma":
            content = export_figma(raw)
        elif tgt == "json":
            content = json.dumps({th: {k: v["value"] for k, v in t.items()} for th, t in themes.items()}, ensure_ascii=False, indent=1) + "\n"
        else:
            raise TokenError(f"target không hỗ trợ: {tgt}")
        f = out_dir / FILES[tgt]
        f.write_text(content, encoding="utf-8")
        written.append(f)
    return written


def list_presets(p: Paths) -> list[str]:
    return sorted(f.name.split(".")[0] for f in (p.tokens / "presets").glob("*.tokens.json"))
