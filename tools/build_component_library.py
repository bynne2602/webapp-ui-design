"""Dựng dataset component + skill/rules/18-component-library.md từ components.jsonl (component_capture.py).

    python tools/build_component_library.py <comp-out>/components.jsonl [--sites <comp-out>/sites-components.jsonl]

Ra:
  docs/dataset/components/<type>.csv   một dòng mỗi mẫu (site, trang, khung, số đo; không ảnh)
  docs/dataset/components/summary.json số mẫu, số site, biến thể theo loại
  skill/rules/18-component-library.md  biến thể từng loại kèm tỷ lệ, số đo trung vị, site ví dụ
  chèn số đo responsive vào 16-responsive.md và số đo theme vào 15-theming-dark-light.md (giữa các dấu chú thích)
Biến thể là nhóm theo đặc trưng đo được (không phải nhãn tự đặt), nên đếm được và kiểm lại được.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
OUTD = ROOT / "docs" / "dataset" / "components"
LIB = ROOT / "skill" / "rules" / "18-component-library.md"
RSP = ROOT / "skill" / "rules" / "16-responsive.md"
THM = ROOT / "skill" / "rules" / "15-theming-dark-light.md"

NAMES = {
    "button": "Nút", "navbar": "Thanh điều hướng (navbar)", "hero": "Hero / màn đầu", "form": "Form", "input": "Ô nhập",
    "pricing": "Bảng giá", "card": "Lưới card có ảnh", "feature_grid": "Lưới tính năng / lợi ích", "footer": "Footer",
    "announcement": "Thanh thông báo trên cùng", "tabs": "Tabs", "accordion": "Accordion / FAQ", "badge": "Badge / chip",
    "testimonial": "Đánh giá / trích dẫn", "stats": "Khối số liệu", "cookie": "Banner cookie", "modal": "Modal / popup",
    "cta_band": "Dải kêu gọi hành động", "table": "Bảng", "carousel": "Carousel", "sidebar": "Sidebar ứng dụng",
    "bottom_bar": "Thanh dưới cố định (phone)", "search": "Ô tìm kiếm", "breadcrumb": "Breadcrumb", "pagination": "Phân trang",
    "logo_strip": "Dải logo khách hàng",
}
ORDER = list(NAMES)


def b(v, cuts, labels):
    for c, l in zip(cuts, labels):
        if v <= c:
            return l
    return labels[-1]


def hb(h):
    return b(h or 0, (32, 44, 56), ("S ≤32", "M 33–44", "L 45–56", "XL >56"))


def rb(r, h=40):
    if r is None:
        return "?"
    return "pill" if r >= h / 2 - 1 else ("bo lớn ≥12" if r >= 12 else ("bo vừa 4–11" if r >= 4 else "vuông 0–3"))


def lum(hexc):
    if not hexc or len(hexc) != 7:
        return None
    r, g, bb = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(bb)


def tone(hexc):
    L = lum(hexc)
    if L is None:
        return "?"
    r, g, bb = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    mx, mn = max(r, g, bb), min(r, g, bb)
    if mx - mn < 24:
        return "đen" if L < 0.05 else ("trắng" if L > 0.85 else "xám")
    return "màu"


VARIANT = {
    "button": lambda c: (c.get("fill"), rb(c["style"].get("radius"), c.get("height", 40)) if c.get("shape") != "pill" else "pill",
                         tone(c["style"].get("bg")) if c.get("fill") == "solid" else "viền", hb(c.get("height"))),
    "navbar": lambda c: (c["viewport"], "hamburger" if c.get("hamburger") else f"{b(c.get('text_links', 0), (0, 3, 7), ('0 link', '1–3 link', '4–7 link', '8+ link'))}",
                         f"logo {c.get('logo_pos')}", "có nút CTA" if c.get("cta_buttons") else "không nút", "dính" if c.get("sticky") else "không dính"),
    "hero": lambda c: (c["viewport"], f"căn {c.get('align')}", f"media {c.get('media')}", f"{min(c.get('ctas', 0), 3)}{'+' if c.get('ctas', 0) >= 3 else ''} nút",
                       "có ô nhập" if c.get("input") else ""),
    "form": lambda c: (c.get("kind"), c.get("layout"), "nhãn hiện" if c.get("visible_labels") else "chỉ placeholder", b(c.get("fields", 0), (1, 3, 6), ("1 trường", "2–3", "4–6", "7+"))),
    "input": lambda c: (hb(c.get("height")), rb(c["style"].get("radius"), c.get("height", 40)), "có viền" if c["style"].get("border_w") else "không viền (nền)"),
    "pricing": lambda c: (f"{c.get('tiers')} gói", "có gói nổi bật" if c.get("highlighted") else "đều nhau", "có công tắc tháng/năm" if c.get("toggle") else "không công tắc",
                          "xếp chồng" if c.get("columns") == "stacked" else "cạnh nhau"),
    "card": lambda c: (c["viewport"], f"{c.get('columns')} cột", "bóng" if c.get("shadow") else ("viền" if c.get("border") else "phẳng"), rb(c.get("radius"), 400)),
    "feature_grid": lambda c: (c["viewport"], f"{c.get('columns')} cột", "có icon" if c.get("icon") else "không icon", "có khung" if c.get("border") or c.get("bg") else "không khung"),
    "footer": lambda c: (c["viewport"], b(c.get("columns", 0), (1, 3, 5), ("1 cột", "2–3 cột", "4–5 cột", "6+ cột")), "nền tối" if c.get("dark") else "nền sáng",
                         "có đăng ký email" if c.get("newsletter") else "", "có MXH" if c.get("social") else ""),
    "announcement": lambda c: ("có link" if c.get("links") else "không link", "đóng được" if c.get("dismiss") else "không đóng", tone(c["style"].get("bg"))),
    "tabs": lambda c: (c.get("style"), b(c.get("tabs", 0), (3, 5), ("≤3 tab", "4–5 tab", "6+ tab"))),
    "accordion": lambda c: ("<details> gốc" if c.get("native") else "nút aria-expanded", b(c.get("items", 0), (4, 8), ("≤4 mục", "5–8", "9+"))),
    "badge": lambda c: (c.get("shape"), "IN HOA" if c.get("upper") else "thường", tone(c["style"].get("bg"))),
    "testimonial": lambda c: ("có ảnh" if c.get("avatar") else "không ảnh", "có sao" if c.get("stars") else "không sao", b(c.get("words", 0), (25, 60), ("ngắn ≤25 từ", "vừa", "dài >60"))),
    "stats": lambda c: (b(c.get("items", 0), (2, 4), ("1–2 số", "3–4 số", "5+ số")),),
    "cookie": lambda c: (c.get("position"), "có nút từ chối" if c.get("reject") else "KHÔNG có từ chối", b(c.get("covers", 0), (0.15, 0.4), ("che ≤15%", "che 15–40%", "che >40%"))),
    "modal": lambda c: (c.get("position"), b(c.get("covers", 0), (0.3, 0.7), ("nhỏ", "vừa", "gần toàn màn"))),
    "cta_band": lambda c: (f"{c.get('buttons')} nút", "nền màu" if c.get("tinted") else "nền trang", "có ô nhập" if c.get("input") else ""),
    "table": lambda c: (b(c.get("cols", 0), (3, 6), ("≤3 cột", "4–6 cột", "7+ cột")), "sọc" if c.get("zebra") else "không sọc"),
    "carousel": lambda c: ("có mũi tên" if c.get("arrows") else "không mũi tên", "có chấm" if c.get("dots") else "không chấm", "có nút dừng" if c.get("pause") else "không nút dừng"),
    "sidebar": lambda c: (b(c.get("width", 0), (96, 200), ("rail ≤96", "hẹp 97–200", "rộng >200")), "có icon" if c.get("icons") else "chỉ chữ"),
    "bottom_bar": lambda c: (f"{min(c.get('items', 0), 6)} mục", "có nhãn" if c.get("labels") else "chỉ icon"),
    "search": lambda c: (hb(c.get("height")), "có icon" if c.get("icon") else "không icon", "có gợi ý" if c.get("suggest") else ""),
    "breadcrumb": lambda c: (b(c.get("items", 0), (3, 5), ("≤3 cấp", "4–5", "6+")),),
    "pagination": lambda c: (b(c.get("items", 0), (5, 9), ("≤5 nút", "6–9", "10+")),),
    "logo_strip": lambda c: (f"{min(c.get('items', 0), 12)} logo", f"{c.get('rows')} hàng", "xám" if c.get("grayscale") else "màu"),
}
NUMERIC = {  # số đo trung vị hiển thị cho mỗi loại
    "button": [("height", "cao"), ("width", "rộng"), ("style.radius", "bo góc"), ("style.size", "cỡ chữ"), ("style.weight", "độ đậm")],
    "navbar": [("box.h", "cao"), ("links", "số link+nút")],
    "hero": [("h1_size", "cỡ H1"), ("h1_words", "số từ H1"), ("height_vh", "cao (× màn)")],
    "form": [("fields", "số trường"), ("input_h", "cao ô"), ("input_radius", "bo ô")],
    "input": [("height", "cao"), ("style.radius", "bo góc"), ("style.size", "cỡ chữ")],
    "pricing": [("tiers", "số gói"), ("feature_items", "dòng tính năng/gói")],
    "card": [("columns", "cột"), ("radius", "bo góc"), ("words", "số từ/card")],
    "feature_grid": [("columns", "cột"), ("words", "số từ/mục")],
    "footer": [("links", "số link"), ("height", "cao")],
    "badge": [("box.h", "cao"), ("style.size", "cỡ chữ"), ("style.radius", "bo góc")],
}


def get(c, path):
    v = c
    for k in path.split("."):
        v = v.get(k) if isinstance(v, dict) else None
    return v


def host(u):
    return urlparse(u).netloc.removeprefix("www.") or u.rsplit("/", 2)[-2]


def load(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        if line.strip():
            rows.append(json.loads(line))
    return rows


def flat(c):
    out = {"site": c["site"], "industry": c.get("industry"), "locale": c.get("locale"), "page": c["page"], "viewport": c["viewport"],
           "type": c["type"], "x": c["box"]["x"], "y": c["box"]["y"], "w": c["box"]["w"], "h": c["box"]["h"], "crop": c.get("crop", "")}
    st_ = c.get("style")
    if not isinstance(st_, dict):
        st_ = {"kind": st_} if st_ is not None else {}
    for k, v in st_.items():
        out["s_" + k] = json.dumps(v) if isinstance(v, (list, dict)) else v
    for k, v in c.items():
        if k in ("site", "industry", "locale", "page", "viewport", "type", "box", "style", "id", "crop", "crop_error"):
            continue
        out[k] = json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v
    out["variant"] = " · ".join(x for x in VARIANT.get(c["type"], lambda _: ())(c) if x)
    return out


def write_csvs(by_type):
    OUTD.mkdir(parents=True, exist_ok=True)
    for t, cs in by_type.items():
        rows = [flat(c) for c in cs]
        keys = []
        for r in rows:
            for k in r:
                if k not in keys:
                    keys.append(k)
        with open(OUTD / f"{t}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)


def med(vals):
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    m = st.median(vals)
    return round(m, 2) if isinstance(m, float) and m < 10 else round(m)


def pct(a, n):
    return f"{100 * a / max(n, 1):.0f}%"


def summarize(by_type):
    summ = {}
    for t, cs in by_type.items():
        sites = {c["site"] for c in cs}
        var = Counter(" · ".join(x for x in VARIANT[t](c) if x) for c in cs) if t in VARIANT else Counter()
        ex = defaultdict(list)
        for c in cs:
            k = " · ".join(x for x in VARIANT[t](c) if x) if t in VARIANT else ""
            h = host(c["site"])
            if h not in ex[k] and len(ex[k]) < 5:
                ex[k].append(h)
        per = defaultdict(Counter)
        for c in cs:
            per[(c["site"], c["page"])][c["viewport"]] += 1
        distinct = sum(max(v.values()) for v in per.values())
        nums = {lab: med([get(c, p) for c in cs]) for p, lab in NUMERIC.get(t, [])}
        summ[t] = {"samples": len(cs), "distinct": distinct, "sites": len(sites), "vn_sites": len({c["site"] for c in cs if c.get("locale") == "vi"}),
                   "by_viewport": dict(Counter(c["viewport"] for c in cs)), "variants": var.most_common(), "examples": dict(ex), "medians": nums}
        if t == "button":
            summ[t]["labels_vi"] = Counter(c.get("label", "").strip() for c in cs if c.get("locale") == "vi" and c.get("label")).most_common(25)
            summ[t]["labels_en"] = Counter(c.get("label", "").strip() for c in cs if c.get("locale") != "vi" and c.get("label")).most_common(25)
            summ[t]["gradient"] = sum(1 for c in cs if isinstance(c["style"], dict) and c["style"].get("gradient"))
            summ[t]["uppercase"] = sum(1 for c in cs if isinstance(c["style"], dict) and c["style"].get("upper"))
        if t == "form":
            summ[t]["placeholder_only"] = sum(1 for c in cs if not c.get("visible_labels"))
        if t == "cookie":
            summ[t]["no_reject"] = sum(1 for c in cs if not c.get("reject"))
        if t == "carousel":
            summ[t]["no_pause"] = sum(1 for c in cs if not c.get("pause"))
    return summ


def lib_md(summ, n_sites, n_comp):
    L = ["# 18 · Thư viện component từ site thật (LIB)", "",
         f"Mỗi loại component dưới đây được **tách từ site thật** bằng `pipeline/collect/component_capture.py`: {n_sites} site có dữ liệu component, {n_comp:,} mẫu (đã bỏ link “bỏ qua tới nội dung” và phần tử ẩn)".replace(",", ".")
         + ", ở 3 khung (desktop 1440, tablet 820, phone 390) và các trang trang chủ, bảng giá, đăng ký/đăng nhập, liên hệ/sản phẩm khi site có.",
         "",
         "**Biến thể** là nhóm theo đặc trưng đo được (kiểu nền, bo góc, số cột, vị trí ảnh…), không phải nhãn tự đặt. Tỷ lệ cho biết site thật hay dùng gì; nó **không** tự động là cách đúng: luôn đối chiếu với luật ở `06-components-patterns.md`, `16-responsive.md`, `08-accessibility.md`.",
         "",
         "**Mẫu** đếm mỗi lần chụp (cùng một navbar ở 3 khung = 3 mẫu, vì bố cục mỗi khung khác nhau). **Khác nhau** đếm mỗi trang một lần (lấy khung có nhiều mẫu nhất), là số thiết kế riêng biệt. Ảnh cắt chỉ lưu nội bộ để nghiên cứu, không phát hành; dữ liệu số đo ở `docs/dataset/components/<loại>.csv`.",
         "", "Loại dưới 500 mẫu khác nhau: " + (", ".join(f"{NAMES[t]} ({summ[t]['distinct']})" for t in ORDER if t in summ and summ[t]["distinct"] < 500) or "không có")
         + ". Lý do là ít site có loại đó (ví dụ sidebar chủ yếu ở trang tài liệu và app, bảng giá chỉ ở site bán gói). Không độn bằng mẫu tự tạo.",
         "", "| Loại | Mẫu | Khác nhau | Site | Site VN | Desktop / Tablet / Phone |", "|---|---|---|---|---|---|"]
    for t in ORDER:
        if t not in summ:
            continue
        s = summ[t]
        bv = s["by_viewport"]
        L.append(f"| [{NAMES[t]}](#{t}) | {s['samples']} | {s['distinct']} | {s['sites']} | {s['vn_sites']} | {bv.get('desktop', 0)} / {bv.get('tablet', 0)} / {bv.get('phone', 0)} |")
    L.append("")
    for i, t in enumerate([t for t in ORDER if t in summ], 1):
        s = summ[t]
        L += [f"## LIB-{i:02d} · {NAMES[t]} <a id=\"{t}\"></a>", "",
              f"{s['samples']} mẫu ({s['distinct']} khác nhau) từ {s['sites']} site ({s['vn_sites']} site Việt Nam)."]
        if s["medians"]:
            L.append("Trung vị: " + ", ".join(f"{k} {v}" for k, v in s["medians"].items() if v is not None) + ".")
        L += ["", "| Biến thể | Mẫu | Tỷ lệ | Ví dụ |", "|---|---|---|---|"]
        shown = 0
        for k, v in s["variants"]:
            if shown >= 12 or v < 2:
                break
            L.append(f"| {k or '—'} | {v} | {pct(v, s['samples'])} | {', '.join(s['examples'].get(k, [])[:4])} |")
            shown += 1
        rest = sum(v for k, v in s["variants"][shown:])
        if rest:
            L.append(f"| (các biến thể ít gặp khác) | {rest} | {pct(rest, s['samples'])} | |")
        L.append("")
        L += notes_for(t, s)
    return "\n".join(L) + "\n"


def notes_for(t, s):
    n = s["samples"]
    out = []
    if t == "button":
        out += [f"- Nút nền gradient: {s['gradient']} mẫu ({pct(s['gradient'], n)}). Chữ IN HOA: {s['uppercase']} ({pct(s['uppercase'], n)}).",
                "- Nhãn hay gặp (site VN): " + ", ".join(f"“{k}” ({v})" for k, v in s["labels_vi"][:15]) + ".",
                "- Nhãn hay gặp (site quốc tế): " + ", ".join(f"“{k}” ({v})" for k, v in s["labels_en"][:15]) + ".",
                "- Luật áp dụng: một nút đặc mỗi vùng (VIS-05), cao ≥ 44px trên phone (RSP-06), không nút gradient (COL-06), nhãn là động từ cụ thể (CNT-02).", ""]
    elif t == "form":
        out += [f"- Form chỉ có placeholder, không nhãn hiển thị: {s['placeholder_only']} ({pct(s['placeholder_only'], n)}). Đây là lỗi phổ biến; luật vẫn là nhãn hiển thị (CMP-01, WCAG 3.3.2).", ""]
    elif t == "cookie":
        out += [f"- Banner cookie không có nút từ chối ngang hàng: {s['no_reject']} ({pct(s['no_reject'], n)}). Nên có “Từ chối” cùng cấp với “Chấp nhận” (UX-10).", ""]
    elif t == "carousel":
        out += [f"- Carousel không có nút dừng: {s['no_pause']} ({pct(s['no_pause'], n)}). Carousel tự chạy phải có nút dừng (CMP-10, WCAG 2.2.2).", ""]
    elif t == "navbar":
        out += ["- Luật áp dụng: phone dùng menu thu gọn có nhãn hoặc tab dưới, desktop 4–7 link + 1 nút chính (RSP-05, CMP-02).", ""]
    elif t == "pricing":
        out += ["- Luật áp dụng: 2–4 gói, một gói gợi ý có lý do, giá và phí rõ trước khi nhập thông tin (BHV-05, BHV-07).", ""]
    return out


def responsive_md(sites):
    per = defaultdict(list)
    for s in sites:
        for r in s.get("responsive") or []:
            vp = r.get("viewport")
            vp = {1440: "desktop", 820: "tablet", 390: "phone"}.get(vp, vp)  # export cũ ghi đè tên khung bằng bề rộng
            if r.get("page") == "home" and vp in ("desktop", "tablet", "phone"):
                per[vp].append(r)
    if not per:
        return ""
    L = ["## Số đo từ site thật", "", f"Đo trên trang chủ của {len(per.get('desktop', []))} site ở 3 khung (`component_capture.py`).", "",
         "| Chỉ số | Desktop 1440 | Tablet 820 | Phone 390 |", "|---|---|---|---|"]
    def col(f):
        return [f(per.get(v, [])) for v in ("desktop", "tablet", "phone")]
    def m(key):
        return lambda rs: str(med([r.get(key) for r in rs if r.get(key)]) or "—")
    def share(pred):
        return lambda rs: pct(sum(1 for r in rs if pred(r)), len(rs)) if rs else "—"
    rows = [("Cỡ chữ thân (trung vị, px)", m("body_size")), ("Cỡ H1 (trung vị, px)", m("h1_size")),
            ("Độ dài dòng (trung vị, ký tự)", m("median_line_chars")), ("max-width container khai báo (trung vị, px)", m("container_max")),
            ("Menu thu gọn (hamburger)", share(lambda r: r.get("nav_hamburger"))),
            ("Có cuộn ngang (lỗi)", share(lambda r: r.get("overflow_x"))),
            ("Có vùng chạm < 24px trong 3 màn đầu", share(lambda r: (r.get("targets_under_24") or 0) > 0)),
            ("Dùng chữ co giãn (clamp/vw)", share(lambda r: r.get("fluid_type"))),
            ("Dùng container query", share(lambda r: r.get("container_queries")))]
    for lab, f in rows:
        L.append(f"| {lab} | " + " | ".join(col(f)) + " |")
    L += ["", "Cách đọc: *max-width container* là giá trị khai báo trong CSS nên ở phone vẫn lớn hơn màn hình (container co theo 100%). *Chữ co giãn* và *container query* tính khi stylesheet của trang có `clamp()`/`vw` cho cỡ chữ hoặc có luật `@container`, kể cả CSS do framework sinh ra, nên là tỷ lệ **có dùng**, không phải tỷ lệ dùng đúng. Vùng chạm < 24px đếm mọi link/nút nhỏ, kể cả link chữ trong đoạn văn (WCAG 2.5.8 miễn trừ trường hợp này), nên con số cao hơn lỗi thật."]
    return "\n".join(L) + "\n"


def theme_md(sites):
    ds = [s["dark_scheme"] for s in sites if s.get("dark_scheme")]
    if not ds:
        return ""
    n = len(ds)
    follows = sum(1 for d in ds if d.get("follows_system"))
    toggle = sum(1 for d in ds if d.get("toggle"))
    meta = sum(1 for d in ds if "dark" in (d.get("meta_color_scheme") or ""))
    return ("**Số đo v6** trên trang chủ của {n} site: {f} site ({fp}) tự đổi màu khi hệ điều hành ở chế độ tối, {t} ({tp}) có công tắc theme thấy được, "
            "{m} ({mp}) khai báo `<meta name=\"color-scheme\">` có dark. {concl}\n"
            ).format(concl="Phần lớn site thật chưa hỗ trợ chế độ tối, nên làm đúng THM-07 là điểm cộng rõ." if follows < n / 2 else "Hơn nửa số site đã theo chế độ tối của hệ thống.",n=n, f=follows, fp=pct(follows, n), t=toggle, tp=pct(toggle, n), m=meta, mp=pct(meta, n))


def inject(path: Path, marker: str, text: str):
    s = path.read_text(encoding="utf-8")
    a, z = f"<!-- {marker} -->", f"<!-- /{marker} -->"
    if a in s and z in s:
        s = s[:s.index(a) + len(a)] + "\n" + text + s[s.index(z):]
    elif a in s:
        s = s.replace(a, a + "\n" + text + z, 1)
    path.write_text(s, encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("components")
    ap.add_argument("--sites")
    a = ap.parse_args(argv)
    comps = load(a.components)
    # link "bỏ qua tới nội dung" là skip link, không phải nút
    comps = [c for c in comps if not (c["type"] == "button" and re.search(r"skip|bỏ qua", c.get("label", ""), re.I))]
    by_type = defaultdict(list)
    for c in comps:
        by_type[c["type"]].append(c)
    write_csvs(by_type)
    summ = summarize(by_type)
    n_sites = len({c["site"] for c in comps})
    (OUTD / "summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
    LIB.write_text(lib_md(summ, n_sites, len(comps)), encoding="utf-8")
    if a.sites:
        sites = load(a.sites)
        inject(RSP, "RESPONSIVE-DATA", responsive_md([s for s in sites if s.get("status") == "ok"]))
        if "<!-- THEME-DATA -->" in THM.read_text(encoding="utf-8"):
            inject(THM, "THEME-DATA", theme_md([s for s in sites if s.get("status") == "ok"]))
    print(f"{len(comps)} mẫu, {n_sites} site, {len(by_type)} loại →", LIB)
    for t in ORDER:
        if t in summ:
            print(f"  {t:14s} {summ[t]['samples']:6d} mẫu  {summ[t]['sites']:5d} site")


if __name__ == "__main__":
    main()
