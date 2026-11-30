"""uid analyze screenshot: palette (median-cut), theme sáng/tối, form factor, ước lượng lề + số cột.

Dựa trên Pillow. Phát hiện vùng component bằng vision model chưa có (P3) — trả về `regions: []` và ghi rõ.
"""
from __future__ import annotations


def _hex(rgb) -> str:
    return "#%02x%02x%02x" % tuple(int(x) for x in rgb[:3])


def palette(img, n=8):
    small = img.convert("RGB").resize((160, int(160 * img.height / max(img.width, 1)) or 1))
    q = small.quantize(colors=n, method=0)
    pal = q.getpalette()[: n * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts) or 1
    return [{"hex": _hex(pal[i * 3:i * 3 + 3]), "share": round(c / total, 3)} for c, i in counts[:n]]


def column_profile(img):
    """Tìm biên trái/phải của nội dung và các khe dọc lặp lại (gợi ý số cột)."""
    g = img.convert("L").resize((240, max(1, int(240 * img.height / max(img.width, 1)))))
    w, h = g.size
    px = g.load()
    energy = []
    for x in range(1, w):
        s = 0
        for y in range(0, h, 2):
            s += abs(px[x, y] - px[x - 1, y])
        energy.append(s)
    mx = max(energy) or 1
    act = [e / mx for e in energy]
    thr = 0.08
    left = next((i for i, v in enumerate(act) if v > thr), 0)
    right = w - 1 - next((i for i, v in enumerate(reversed(act)) if v > thr), 0)
    # khe = đoạn liên tục năng lượng thấp bên trong vùng nội dung
    gaps, run = [], 0
    for i in range(left, right):
        if act[i] < thr / 2:
            run += 1
        else:
            if run >= 3:
                gaps.append(i - run // 2)
            run = 0
    return {"content_left_pct": round(left / w * 100, 1), "content_right_pct": round(right / w * 100, 1),
            "estimated_columns": max(1, len(gaps) + 1) if len(gaps) < 6 else "≥6 (lưới dày hoặc nhiều chi tiết)"}


def analyze(path) -> dict:
    from PIL import Image  # type: ignore
    img = Image.open(path)
    w, h = img.size
    pal = palette(img)
    from ..validate.contrast import luminance, parse_color
    lum = sum(luminance(parse_color(c["hex"])) * c["share"] for c in pal)
    ratio = h / max(w, 1)
    ff = "phone" if w <= 500 or ratio > 1.7 else "tablet" if w < 1100 and ratio > 1.1 else "desktop"
    from ..retrieval.visual import dhash
    return {"size": [w, h], "form_factor_guess": ff, "theme_guess": "dark" if lum < 0.25 else "light",
            "palette": pal, "grid": column_profile(img), "phash": dhash(path),
            "regions": [], "notes": ["phát hiện vùng component (bbox) cần model vision — chưa có ở bản này (P3)"]}
