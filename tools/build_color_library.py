"""Dựng skill/rules/14-color-library.md từ docs/dataset/sites.csv (+ visual-notes.jsonl nếu có).

Luật dựng bảng nguyên mẫu (để không chép màu thương hiệu và không sinh màu "dơ"):
- chỉ site status=ok và chữ/nền đo được đạt ≥ 3:1 (bỏ site chữ nằm trên ảnh/video, lớp phủ cookie);
- nhóm theo (kiểu nền, họ màu nhấn); chỉ giữ nhóm ≥ MIN_GROUP site, giá trị là trung vị OKLab;
- accent phải khác nền (ΔL ≥ 0.08 hoặc khác họ màu), muted phải nhạt hơn chữ chính;
- nền tối không đen tuyền (OKLab L ≥ 0.18 ≈ #121212, theo COL-05);
- accent bị giới hạn chroma ≤ 0.16 (dưới ngưỡng neon C ≥ 0.20) rồi chỉnh contrast AA.
Chạy: python tools/build_color_library.py
"""
from __future__ import annotations

import csv
import json
import math
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_dataset import (contrast, fix_contrast, from_oklab, hue_name, lum, oklab,  # noqa: E402
                             oklch, temp)

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "docs" / "dataset" / "sites.csv"
NOTES = ROOT / "docs" / "dataset" / "visual-notes.jsonl"
LIB = ROOT / "skill" / "rules" / "14-color-library.md"
MIN_GROUP = 3
MAX_CHROMA = 0.16
DARK_FLOOR_L = 0.18
NEUTRAL = {"đen", "xám", "trắng"}


def host(u):
    return urlparse(u).netloc.removeprefix("www.")


def valid(h):
    return isinstance(h, str) and len(h) == 7 and h.startswith("#")


def clamp_chroma(h, cmax):
    L, a, b = oklab(h)
    c = math.hypot(a, b)
    if c <= cmax:
        return h
    k = cmax / c
    return from_oklab(L, a * k, b * k)


def lift_dark(h):
    L, a, b = oklab(h)
    return from_oklab(max(L, DARK_FLOOR_L), a, b)


def load_rows():
    rows = []
    for r in csv.DictReader(open(CSV, encoding="utf-8")):
        if r["status"] != "ok":
            continue
        for k in ("accent_bg_share", "neon_share", "gradient_area"):
            r[k] = float(r[k] or 0)
        for k in ("gradient_count", "gradient_text", "glow", "backdrop_blur", "dark"):
            r[k] = int(float(r[k] or 0))
        rows.append(r)
    return rows


def usable(r):
    if not (valid(r["bg"]) and valid(r["text"]) and valid(r["accent"])):
        return False
    return contrast(r["text"], r["bg"]) >= 3


def accent_family(r):
    acc, bg = r["accent"], r["bg"]
    fam = hue_name(acc)
    if fam in NEUTRAL:
        return "trung tính"
    # accent gần trùng nền → không phải điểm nhấn thật
    if abs(oklab(acc)[0] - oklab(bg)[0]) < 0.08 and hue_name(bg) == fam:
        return None
    return fam


def base_of(r):
    if r["dark"] or lum(r["bg"]) < 0.18:
        return "tối"
    if lum(r["bg"]) > 0.93 and temp(r["bg"]) == "trung tính":
        return "trắng"
    return f"sáng {temp(r['bg'])}"


def med(rs, key):
    vals = [oklab(x[key]) for x in rs if valid(x.get(key))]
    if not vals:
        return None
    return from_oklab(*(st.median(v[i] for v in vals) for i in range(3)))


def _tone(h, L, cmax):
    """Giữ hue của h, đặt độ sáng OKLab = L, chroma ≤ cmax."""
    l0, a, b = oklab(h)
    c = math.hypot(a, b)
    k = min(1.0, cmax / c) if c > 1e-6 else 0.0
    return from_oklab(L, a * k, b * k)


def counterpart(a):
    """Sinh theme còn lại (sáng → tối hoặc tối → sáng) theo COL-05 / THM, rồi chỉnh contrast."""
    neutral = a["fam"] == "trung tính"
    if not a["dark"]:  # sinh bản tối
        bg = _tone(a["bg"], 0.19, 0.012)
        surface = _tone(a["bg"], 0.225, 0.012)
        raised = _tone(a["bg"], 0.26, 0.012)
        text = fix_contrast(_tone(a["text"], 0.93, 0.01), bg, 12.0)
        muted = fix_contrast(_tone(a["muted"], 0.74, 0.012), bg, 4.6)
        border = fix_contrast(_tone(a["bg"], 0.31, 0.012), bg, 1.25)
        strong = fix_contrast(_tone(a["bg"], 0.52, 0.012), bg, 3.0)
        if neutral:
            acc, on, link = text, bg, text
        else:
            acc = fix_contrast(_tone(a["accent"], 0.72, 0.13), bg, 4.6)
            on = _tone(a["bg"], 0.17, 0.01)
            acc = fix_contrast(acc, on, 4.6)
            link = fix_contrast(_tone(a["accent"], 0.78, 0.12), bg, 4.6)
    else:  # sinh bản sáng
        bg = "#ffffff"
        surface = _tone(a["bg"], 0.975, 0.008)
        raised = "#ffffff"
        text = fix_contrast(_tone(a["text"], 0.22, 0.02), bg, 12.0)
        muted = fix_contrast(_tone(a["muted"], 0.50, 0.02), bg, 4.6)
        border = fix_contrast(_tone(a["bg"], 0.90, 0.01), bg, 1.25)
        strong = fix_contrast(_tone(a["bg"], 0.62, 0.01), bg, 3.0)
        if neutral:
            acc, on, link = text, "#ffffff", text
        else:
            on = "#ffffff"
            acc = fix_contrast(_tone(a["accent"], 0.52, MAX_CHROMA), on, 4.6)
            link = fix_contrast(acc, bg, 4.6)
    return dict(bg=bg, surface=surface, raised=raised, text=text, muted=muted, border=border,
                border_strong=strong, accent=acc, on=on, link=link)


def harden(t):
    """Chữ, link, viền input phải đạt trên cả nền và mặt."""
    for k, tgt in (("text", 4.6), ("muted", 4.6), ("link", 4.6), ("border_strong", 3.05)):
        for srf in ("bg", "surface"):
            t[k] = fix_contrast(t[k], t[srf], tgt)
    return t


def check_pair(t):
    """Trả danh sách lỗi contrast của một theme."""
    errs = []
    for k, tgt in (("text", 4.5), ("muted", 4.5), ("link", 4.5), ("border_strong", 3.0)):
        for s in ("bg", "surface"):
            if contrast(t[k], t[s]) < tgt:
                errs.append(f"{k}/{s} {contrast(t[k], t[s]):.2f}")
    if contrast(t["on"], t["accent"]) < 4.5:
        errs.append(f"on/accent {contrast(t['on'], t['accent']):.2f}")
    if contrast(t["muted"], t["bg"]) >= contrast(t["text"], t["bg"]):
        errs.append("muted không nhạt hơn text")
    return errs


def build_palettes(rows):
    groups = defaultdict(list)
    for r in rows:
        if not usable(r):
            continue
        fam = accent_family(r)
        if fam is None:
            continue
        groups[(base_of(r), fam)].append(r)
    out = []
    for (base, fam), rs in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len(rs) < MIN_GROUP:
            continue
        bg = med(rs, "bg")
        dark = base == "tối"
        if dark:
            bg = lift_dark(bg)
        surface = med(rs, "surface") or bg
        if dark:
            # mặt nổi sáng hơn nền một bậc
            L, a, b = oklab(bg)
            sL = oklab(surface)[0]
            surface = from_oklab(max(sL, L + 0.035), a, b)
        else:
            L, a, b = oklab(bg)
            if abs(oklab(surface)[0] - L) > 0.06:
                surface = "#ffffff" if L < 0.995 else from_oklab(L - 0.02, a, b)
        text = fix_contrast(med(rs, "text"), bg, 7.0) if not dark else _tone(med(rs, "text"), 0.93, 0.01)
        muted = med(rs, "muted")
        if not muted or contrast(muted, bg) >= contrast(text, bg) - 1.0:
            muted = from_oklab(*[0.55 * x + 0.45 * y for x, y in zip(oklab(text), oklab(bg))])
        muted = fix_contrast(muted, bg, 4.6)
        accent_raw = med(rs, "accent")
        if fam == "trung tính":
            accent = text
        else:
            accent = clamp_chroma(accent_raw, MAX_CHROMA)
        # chữ trắng trên nút có màu; chỉ màu rất sáng (vàng, mint) mới dùng chữ tối
        on = "#111111" if oklab(accent)[0] > 0.80 else "#ffffff"
        acc = fix_contrast(accent, on, 4.6)
        if contrast(acc, on) < 4.5:
            on = "#111111" if on == "#ffffff" else "#ffffff"
            acc = fix_contrast(accent, on, 4.6)
        if fam == "trung tính" and dark:
            on = bg
        border = fix_contrast(from_oklab(*[0.86 * x + 0.14 * y for x, y in zip(oklab(bg), oklab(text))]), bg, 1.25)
        border_strong = fix_contrast(border, bg, 3.0)
        link = fix_contrast(acc, bg, 4.6) if fam != "trung tính" else text
        L_, C_, _ = oklch(acc)
        out.append(dict(base=base, fam=fam, n=len(rs), dark=dark,
                        industries=Counter(r["industry"] for r in rs).most_common(4),
                        sites=sorted({host(r["url"]) for r in rs})[:8],
                        bg=bg, surface=surface, text=text, muted=muted, border=border,
                        border_strong=border_strong, accent=acc, on=on, link=link,
                        accent_raw=accent_raw, chroma=C_))
        harden(out[-1])
        out[-1]["alt"] = harden(counterpart(out[-1]))
        bad = check_pair(out[-1]) + ["(alt) " + e for e in check_pair(out[-1]["alt"])]
        if bad:
            raise SystemExit(f"PAL {base}/{fam} lỗi contrast: {bad}")
    return out


def load_notes():
    if not NOTES.exists():
        return []
    return [json.loads(x) for x in NOTES.read_text(encoding="utf-8").splitlines() if x.strip()]


def smell_stats(notes):
    full = [n for n in notes if n.get("good") is not None or n.get("ai_smell") is not None]
    cats = {"gradient (nền, nút, chữ)": ("gradient",), "glow / phát sáng / neon": ("glow", "phát sáng", "neon"),
            "sparkle, icon lấp lánh 'AI'": ("sparkle", "lấp lánh"), "minh hoạ 3D/isometric chung chung": ("3d", "isometric")}
    cnt = Counter()
    for n in full:
        s = " ".join(n.get("ai_smell") or []).lower()
        for k, keys in cats.items():
            if any(w in s for w in keys):
                cnt[k] += 1
    clean = sum(1 for n in full if not n.get("ai_smell"))
    return len(full), clean, cnt


ROLES = [("Nền", "color.bg.default", "bg"), ("Mặt", "color.surface.default", "surface"),
         ("Chữ chính", "color.text.default", "text"), ("Chữ phụ", "color.text.muted", "muted"),
         ("Viền", "color.border.default", "border"), ("Viền input", "color.border.strong", "border_strong"),
         ("Nút chính", "color.action.primary", "accent"), ("Chữ trên nút", "color.action.on-primary", "on"),
         ("Link", "color.text.link", "link")]


def cell(t, key):
    v = t[key]
    if key in ("bg", "surface"):
        return f"`{v}`"
    if key == "on":
        return f"`{v}` · {contrast(v, t['accent']):.1f}:1"
    if key == "accent":
        return f"`{v}`"
    note = " (trang trí)" if key == "border" else ""
    return f"`{v}` · {contrast(v, t['bg']):.1f}:1{note}"


def pct(k, n):
    return f"{100 * k / max(n, 1):.0f}%"


def write(rows, pals, notes):
    n = len(rows)
    use = [r for r in rows if usable(r)]
    grad = sum(r["gradient_count"] > 0 for r in rows)
    big = sum(r["gradient_area"] >= 0.05 for r in rows)
    gtext = sum(r["gradient_text"] > 0 for r in rows)
    glow = sum(r["glow"] > 0 for r in rows)
    neon = sum(r["neon_share"] > 0.01 for r in rows)
    blur = sum(r["backdrop_blur"] > 0 for r in rows)
    dark = sum(r["dark"] > 0 for r in rows)
    shares = sorted(r["accent_bg_share"] for r in rows)
    q = lambda p: shares[min(len(shares) - 1, int(p * len(shares)))] if shares else 0
    nn, clean, smell = smell_stats(notes)
    neutral_acc = sum(1 for r in use if accent_family(r) == "trung tính")

    L = ["# 14 · Kho màu từ site thật (PAL)", "",
         f"Kho màu này dựng từ bộ dữ liệu site thật của dự án (`docs/dataset/`): {n} site chụp được trong 32 ngành, "
         f"trong đó {len(use)} site có chữ và nền đo được đủ tin cậy (chữ/nền ≥ 3:1). Site có chữ nằm trên ảnh, video hoặc bị lớp phủ cookie che bị loại khỏi phần bảng màu.",
         "",
         "Mỗi bảng là **nguyên mẫu** của một nhóm site cùng kiểu nền và cùng họ màu nhấn: lấy trung vị trong OKLab, "
         f"chỉ giữ nhóm có ít nhất {MIN_GROUP} site (không có bảng nào là màu của riêng một thương hiệu), rồi chỉnh cho đạt WCAG 2.2 AA. "
         f"Màu nhấn bị giới hạn chroma ≤ {MAX_CHROMA} trong OKLCH, thấp hơn ngưỡng neon (C ≥ 0.20, L ≥ 0.70, xem `COL-07`). "
         "Nền tối được nâng tối thiểu khoảng `#121212` thay vì đen tuyền (`COL-05`). Danh sách \"Quan sát ở\" để kiểm chứng, không phải để sao chép.",
         "",
         "Cách dùng: chọn bảng hợp ngành (`13-industries.md`) và hướng thiết kế, gán vào token vai trò (`COL-03`). "
         "Có màu brand thì thay `color.action.primary` và sinh lại thang theo `COL-08`, rồi kiểm contrast lại.",
         "",
         "## PAL-00 · Site thật dùng màu thế nào", "",
         f"Số đo trên {n} site (desktop 1440×900, chế độ sáng):", "",
         "| Hiện tượng | Số site | Tỷ lệ |", "|---|---|---|",
         f"| Có ít nhất một khối gradient (> 4.000px²) | {grad} | {pct(grad, n)} |",
         f"| Gradient chiếm ≥ 5% diện tích trang | {big} | {pct(big, n)} |",
         f"| Chữ gradient | {gtext} | {pct(gtext, n)} |",
         f"| Bóng phát sáng (glow) | {glow} | {pct(glow, n)} |",
         f"| Màu neon chiếm > 1% diện tích | {neon} | {pct(neon, n)} |",
         f"| Kính mờ (backdrop-filter) | {blur} | {pct(blur, n)} |",
         f"| Nền tối làm mặc định | {dark} | {pct(dark, n)} |", "",
         "Đọc số liệu cho đúng:", "",
         f"- **Gradient phổ biến, nhưng gần như toàn là loại \"không thấy\".** Hơn nửa số site có gradient, chủ yếu là lớp phủ tối trên ảnh/video để chữ đọc được và nền chuyển tông rất nhẹ. Đó là các trường hợp (a) và (b) mà `COL-06` cho phép. Gradient trang trí nhiều màu, chữ gradient ({pct(gtext, n)}) và glow ({pct(glow, n)}) là thiểu số; neon diện rộng gần như không có ({neon} site).",
         f"- **Màu nằm ở điểm nhấn, không phủ nền.** Diện tích nền có màu (không trung tính) trên tổng nền: trung vị {q(.5):.0%}, 75% site ≤ {q(.75):.0%}, 90% ≤ {q(.9):.0%}. Đây là bằng chứng thực tế cho `COL-01`.",
         f"- **Có site không cần màu nhấn.** {neutral_acc}/{len(use)} site ({pct(neutral_acc, len(use))}) dùng nút đen hoặc trắng làm hành động chính, nhấn bằng độ đậm và khoảng trắng; hay gặp ở thời trang, agency, sản phẩm cao cấp.",
         f"- **Kính mờ chủ yếu ở header dính và menu**, đúng phạm vi \"lớp nổi tạm thời\" của `COL-07`.",
         f"- Tỷ lệ nền tối {pct(dark, n)} có thể cao hơn thực tế vì một số site được tính là tối do modal/overlay mở lúc chụp.",
         ""]
    if nn:
        L += [f"Ghi chú bằng mắt trên {nn} site: {clean} site ({pct(clean, nn)}) không có dấu hiệu \"chất AI\" nào. Ở các site còn lại, dấu hiệu hay gặp:", "",
              "| Dấu hiệu | Số site |", "|---|---|"]
        L += [f"| {k} | {v} |" for k, v in smell.most_common()]
        L += ["", "Các site được ghi \"tốt\" thường nhấn bằng: một màu thương hiệu đặc, đổi màu một phần tiêu đề thay vì gradient, ảnh thật thay minh hoạ, nút đen/trắng và typography lớn.", ""]
    L += ["## Bảng màu nguyên mẫu", "",
          f"{len(pals)} bảng, xếp theo số site trong nhóm. Contrast ghi cạnh mỗi màu là so với nền (hoặc với chữ trên nút).", ""]
    for i, a in enumerate(pals, 1):
        inds = ", ".join(f"{k} ({v})" for k, v in a["industries"])
        acc_name = "đen/trắng (không màu nhấn)" if a["fam"] == "trung tính" else a["fam"]
        L += [f"### PAL-{i:02d} · Nền {a['base']}, nhấn {acc_name} ({a['n']} site)", "",
              f"Ngành hay gặp: {inds}.", "",
              "| Vai trò | Token | " + ("Tối (đo được)" if a["dark"] else "Sáng (đo được)") + " | " + ("Sáng (sinh theo THM)" if a["dark"] else "Tối (sinh theo THM)") + " |",
              "|---|---|---|---|"] + [
              f"| {lab} | `{tok}` | {cell(a, key)} | {cell(a['alt'], key)} |" for lab, tok, key in ROLES] + ["",
              "Quan sát ở: " + ", ".join(a["sites"]) + ("…" if a["n"] > len(a["sites"]) else "") + ".", ""]
    L += ["## Quy tắc khi dùng kho màu", "",
          "- **PHẢI** giữ một màu nhấn cho hành động chính; màu trạng thái (success, warning, danger, info) lấy từ token chuẩn, không lấy từ bảng.",
          "- **PHẢI** kiểm contrast lại sau khi thay màu brand (`COL-04`).",
          "- **KHÔNG** lấy bảng nền tối rồi thêm màu neon hay glow cho \"công nghệ\"; làm dark mode theo `COL-05`.",
          "- **KHÔNG** thêm gradient vào bảng: nếu cần gradient thì phải thuộc 5 trường hợp của `COL-06`.",
          "- **NÊN** dùng bảng \"không màu nhấn\" (nút đen/trắng) cho thời trang, kiến trúc, agency, sản phẩm cao cấp.",
          "- Biểu đồ dùng bộ màu dữ liệu an toàn mù màu (`COL-10`), không lấy màu nhấn làm series duy nhất.",
          "",
          "Số đo từng site: `docs/dataset/sites.csv`. Ghi chú bố cục: `docs/dataset/visual-notes.jsonl`. "
          "Cách đo: `pipeline/collect/dataset_capture.py`; dựng lại file này: `python tools/build_color_library.py`."]
    LIB.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"rows={n} usable={len(use)} palettes={len(pals)} notes={nn}")


def main():
    rows = load_rows()
    pals = build_palettes(rows)
    write(rows, pals, load_notes())


if __name__ == "__main__":
    main()
