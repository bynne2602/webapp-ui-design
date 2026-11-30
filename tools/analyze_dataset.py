"""Phân tích kết quả chụp site thật (pipeline/collect/dataset_capture.py) thành dữ liệu + kho màu.

Đầu vào : thư mục out/ (mỗi site một thư mục có done.json, metrics-*.json, ảnh jpg).
Đầu ra  : docs/dataset/sites.jsonl      — số đo từng site (không kèm ảnh)
          docs/dataset/summary.md       — thống kê toàn bộ dataset
          (kho màu skill/rules/14-color-library.md dựng bằng tools/build_color_library.py từ sites.csv)

Ảnh chụp KHÔNG được chép vào repo (chỉ nghiên cứu nội bộ). Màu sắc là số đo, không phải tài sản thương hiệu;
bảng màu trong skill là bảng "nguyên mẫu" gộp từ nhiều site rồi chỉnh cho đạt contrast, có ghi site quan sát.
Chạy: python tools/analyze_dataset.py <out_dir> [--csv pipeline/sites/dataset-v1.csv]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "dataset"
LIB = ROOT / "skill" / "rules" / "14-color-library.md"


# ---------- màu ----------
def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb2hex(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in c)


def _lin(v):
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def _delin(v):
    v = max(0.0, min(1.0, v))
    return 255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)


def lum(h):
    r, g, b = (_lin(v) for v in hex2rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def oklab(h):
    r, g, b = (_lin(v) for v in hex2rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def from_oklab(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return rgb2hex((_delin(r), _delin(g), _delin(bb)))


def oklch(h):
    L, a, b = oklab(h)
    return L, math.hypot(a, b), (math.degrees(math.atan2(b, a)) + 360) % 360


def is_neon(h):
    L, C, _ = oklch(h)
    return C >= 0.20 and L >= 0.70


HUES = [(20, "đỏ"), (45, "cam"), (70, "vàng đất"), (105, "vàng"), (135, "xanh lá mạ"), (165, "xanh lá"),
        (200, "xanh ngọc"), (235, "xanh lơ"), (275, "xanh dương"), (305, "chàm"), (335, "tím"), (360, "hồng")]


def hue_name(h):
    L, C, H = oklch(h)
    if C < 0.035:
        return "đen" if L < 0.3 else ("xám" if L < 0.9 else "trắng")
    for lim, name in HUES:
        if H < lim:
            return name
    return "đỏ"


def temp(h):
    L, a, b = oklab(h)
    if math.hypot(a, b) < 0.006:
        return "trung tính"
    return "ấm" if b > 0.004 or a > 0.01 else "lạnh"


def fix_contrast(fg, bg, target):
    """Đẩy L của fg ra xa bg tới khi đạt target (giữ hue/chroma)."""
    L, a, b = oklab(fg)
    darker = lum(bg) > 0.18
    for _ in range(60):
        if contrast(fg, bg) >= target:
            return fg
        L = L - 0.015 if darker else L + 0.015
        L = max(0.0, min(1.0, L))
        fg = from_oklab(L, a, b)
    return fg


# ---------- đọc dữ liệu ----------
def load(out_dir: Path, csv_path: Path):
    meta = {r["url"]: r for r in csv.DictReader(open(csv_path, encoding="utf-8"))}
    sites = []
    for d in sorted(p for p in out_dir.iterdir() if p.is_dir()):
        dj = d / "done.json"
        if not dj.exists():
            continue
        rec = json.loads(dj.read_text(encoding="utf-8"))
        rec["dir"] = d
        for kind in ("desktop", "phone"):
            f = d / f"metrics-{kind}.json"
            rec[f"m_{kind}"] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
        rec.setdefault("industry", meta.get(rec["url"], {}).get("industry", ""))
        sites.append(rec)
    return sites


def pixel_palette(img_path: Path, k=6):
    try:
        from PIL import Image
    except ImportError:
        return []
    if not img_path.exists():
        return []
    im = Image.open(img_path).convert("RGB")
    im.thumbnail((360, 360))
    q = im.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: k * 3]
    counts = sorted(q.getcolors(), reverse=True)
    tot = sum(c for c, _ in counts)
    return [[rgb2hex(pal[i * 3:i * 3 + 3]), round(c / tot, 3)] for c, i in counts]


def roles(m):
    """Suy ra vai trò màu từ số đo diện tích của một trang (desktop)."""
    c = m["color"]
    bgs = [(h, a) for h, a in c.get("backgrounds", []) if h.startswith("#")]
    txt = [(h, a) for h, a in c.get("text", []) if h.startswith("#")]
    if not bgs or not txt:
        return None
    bg = bgs[0][0]
    tot_bg = sum(a for _, a in bgs) or 1
    surface = next((h for h, a in bgs[1:] if abs(lum(h) - lum(bg)) < 0.12 and a / tot_bg > 0.03), bg)
    text = max(txt[:4], key=lambda t: t[1])[0]
    neutral_txt = [h for h, a in txt if oklch(h)[1] < 0.05 and h != text]
    muted = next((h for h in neutral_txt if contrast(h, bg) < contrast(text, bg)), None)
    accent, on_accent = None, None
    for pair, _n in c.get("buttons", []):
        fg, _, b = pair.partition(" on ")
        if b.startswith("#") and oklch(b)[1] > 0.04:
            accent, on_accent = b, fg
            break
    if not accent:
        chroma_txt = [h for h, a in txt if oklch(h)[1] > 0.06]
        chroma_bg = [h for h, a in bgs if oklch(h)[1] > 0.06]
        accent = (chroma_bg or chroma_txt or [None])[0]
    if not accent:
        # nút đen/trắng: thương hiệu đơn sắc
        for pair, _n in c.get("buttons", []):
            fg, _, b = pair.partition(" on ")
            if b.startswith("#") and contrast(b, bg) > 3:
                accent, on_accent = b, fg
                break
    chroma_area = sum(a for h, a in bgs if oklch(h)[1] > 0.06) / tot_bg
    neon_area = sum(a for h, a in bgs + txt if is_neon(h)) / max(1, sum(a for _, a in bgs + txt))
    return {"bg": bg, "surface": surface, "text": text, "muted": muted, "accent": accent, "on_accent": on_accent,
            "accent_bg_share": round(chroma_area, 3), "neon_share": round(neon_area, 4),
            "dark": lum(bg) < 0.1}


# ---------- tổng hợp ----------
def analyze(sites):
    rows = []
    for s in sites:
        m = s.get("m_desktop")
        r = {"url": s["url"], "industry": s.get("industry", ""), "locale": s.get("locale", ""), "status": s["status"],
             "captured_at": s.get("captured_at"), "robots": s.get("robots")}
        if s["status"] == "ok" and m:
            col = m["color"]
            ro = roles(m)
            r.update({
                "title": (m.get("title") or "")[:120], "lang": m.get("lang"),
                "fonts": [f for f, _ in m.get("type", {}).get("fonts", [])[:3]],
                "sizes": [s_ for s_, _ in m.get("type", {}).get("sizes", [])[:8]],
                "roles": ro,
                "gradient_count": col.get("gradient_count", 0), "gradient_area": col.get("gradient_area_ratio", 0),
                "gradient_text": col.get("gradient_text", 0), "glow": col.get("glow_shadows", 0) + col.get("text_glow", 0),
                "backdrop_blur": col.get("backdrop_blur", 0),
                "page_height": m.get("page", {}).get("height"), "sections": m.get("page", {}).get("sections"),
                "radius": m.get("shape", {}).get("button_radius") if isinstance(m.get("shape"), dict) else None,
                "libs": [k for k, v in (m.get("libs") or {}).items() if v],
                "components": {k: v for k, v in (m.get("components") or {}).items() if v},
                "dark_scheme_css": (m.get("css") or {}).get("dark_scheme"),
                "reduced_motion_css": (m.get("css") or {}).get("reduced_motion"),
                "pixels": pixel_palette(s["dir"] / "desktop.jpg"),
            })
        rows.append(r)
    return rows


def archetypes(rows):
    """Gộp site theo (nền sáng/tối + nhiệt độ nền, họ màu nhấn) → bảng màu nguyên mẫu."""
    groups = defaultdict(list)
    for r in rows:
        ro = r.get("roles")
        if not ro or not ro.get("accent"):
            continue
        # chữ trên ảnh/video hoặc lớp phủ cookie làm số đo nền sai → không đưa vào bảng nguyên mẫu
        if contrast(ro["text"], ro["bg"]) < 3:
            continue
        base = "tối" if ro["dark"] else ("trắng" if lum(ro["bg"]) > 0.93 and temp(ro["bg"]) == "trung tính" else f"sáng {temp(ro['bg'])}")
        groups[(base, hue_name(ro["accent"]))].append(r)
    out = []
    for (base, hue), rs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        def med(key):
            vals = [oklab(x["roles"][key]) for x in rs if x["roles"].get(key)]
            if not vals:
                return None
            return from_oklab(*(st.median(v[i] for v in vals) for i in range(3)))
        bg, surface, text, muted, accent = (med(k) for k in ("bg", "surface", "text", "muted", "accent"))
        muted = muted or (from_oklab(*[0.5 * (x + y) for x, y in zip(oklab(text), oklab(bg))]))
        text = fix_contrast(text, bg, 7.0)
        muted = fix_contrast(muted, bg, 4.6)
        on = "#ffffff" if contrast("#ffffff", accent) >= contrast("#111111", accent) else "#111111"
        acc_btn = fix_contrast(accent, on if on == "#ffffff" else "#ffffff", 4.6) if on == "#ffffff" else accent
        if contrast(on, acc_btn) < 4.5:
            on = "#111111" if on == "#ffffff" else "#ffffff"
            acc_btn = fix_contrast(acc_btn, on, 4.6)
        border = fix_contrast(from_oklab(*[0.85 * x + 0.15 * y for x, y in zip(oklab(bg), oklab(text))]), bg, 1.2)
        border_strong = fix_contrast(border, bg, 3.0)
        link = fix_contrast(accent, bg, 4.6)
        out.append({"base": base, "hue": hue, "n": len(rs), "industries": Counter(r["industry"] for r in rs).most_common(4),
                    "sites": [r["url"] for r in rs][:6],
                    "bg": bg, "surface": surface, "text": text, "muted": muted, "border": border, "border_strong": border_strong,
                    "accent": acc_btn, "on_accent": on, "link": link,
                    "accent_raw": accent})
    return out


def write_outputs(rows, arch):
    DOCS.mkdir(parents=True, exist_ok=True)
    with open(DOCS / "sites.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    ok = [r for r in rows if r["status"] == "ok" and r.get("roles")]
    st_count = Counter(r["status"] for r in rows)
    n = len(ok) or 1
    grad_sites = [r for r in ok if r["gradient_count"]]
    grad_big = [r for r in ok if r["gradient_area"] >= 0.05]
    grad_text = [r for r in ok if r["gradient_text"]]
    glow = [r for r in ok if r["glow"]]
    neon = [r for r in ok if r["roles"]["neon_share"] > 0.01]
    blur = [r for r in ok if r["backdrop_blur"]]
    dark = [r for r in ok if r["roles"]["dark"]]
    accent_share = sorted(r["roles"]["accent_bg_share"] for r in ok)
    fonts = Counter(f.split(",")[0].strip("'\" ") for r in ok for f in r["fonts"][:1])
    libs = Counter(l for r in ok for l in r["libs"])
    pct = lambda k: f"{100 * k / n:.0f}%"
    def pctl(xs, q):
        return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else 0

    # ---------- summary.md ----------
    s = ["# Bộ dữ liệu giao diện site thật — tóm tắt", "",
         f"Chụp {len(rows)} site trong {len(set(r['industry'] for r in rows))} ngành. Kết quả: "
         + ", ".join(f"{k} {v}" for k, v in st_count.most_common()) + ".",
         "Ảnh chụp chỉ lưu nội bộ để nghiên cứu (không phát hành). File `sites.jsonl` chứa số đo từng site.", "",
         "## Màu", f"- Nền tối làm mặc định: {len(dark)} site ({pct(len(dark))}).",
         f"- Diện tích nền có màu (không trung tính) trên tổng nền: trung vị {pctl(accent_share, .5):.0%}, 75% site ≤ {pctl(accent_share, .75):.0%}, 90% ≤ {pctl(accent_share, .9):.0%}.",
         f"- Có ít nhất một gradient (khối > 4.000px²): {len(grad_sites)} site ({pct(len(grad_sites))}); gradient chiếm ≥ 5% diện tích trang: {len(grad_big)} ({pct(len(grad_big))}).",
         f"- Chữ gradient: {len(grad_text)} site ({pct(len(grad_text))}). Bóng phát sáng (glow): {len(glow)} ({pct(len(glow))}). Màu neon > 1% diện tích: {len(neon)} ({pct(len(neon))}). Kính mờ (backdrop-filter): {len(blur)} ({pct(len(blur))}).",
         "", "## Font (font chính theo diện tích chữ)", ""] + [f"- {f}: {c}" for f, c in fonts.most_common(20)] + \
        ["", "## Thư viện nhận diện được", ""] + [f"- {l}: {c}" for l, c in libs.most_common(20)] + \
        ["", "## Theo ngành", "", "| Ngành | Site ok | Nền tối | Có gradient lớn | Glow/neon |", "|---|---|---|---|---|"]
    for ind in sorted(set(r["industry"] for r in ok)):
        rs = [r for r in ok if r["industry"] == ind]
        s.append(f"| {ind} | {len(rs)} | {sum(r['roles']['dark'] for r in rs)} | {sum(r['gradient_area'] >= .05 for r in rs)} | {sum(bool(r['glow']) or r['roles']['neon_share'] > .01 for r in rs)} |")
    (DOCS / "summary.md").write_text("\n".join(s) + "\n", encoding="utf-8")

    # 14-color-library.md dựng riêng từ sites.csv bằng tools/build_color_library.py (luật chặt hơn)
    print(f"ok={len(ok)} archetypes={len(arch)} →", DOCS, "(chạy tiếp tools/build_color_library.py)")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("--csv", default=str(ROOT / "pipeline" / "sites" / "dataset-v1.csv"))
    a = ap.parse_args(argv)
    sites = load(Path(a.out_dir), Path(a.csv))
    rows = analyze(sites)
    write_outputs(rows, archetypes(rows))


if __name__ == "__main__":
    main()
