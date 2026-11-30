"""uid check polish — đo "độ tinh" của UI đang chạy (computed style trong trình duyệt).

Bắt những lỗi làm UI trông nghiệp dư mà máy đo được: khoảng cách lệch thang 4px, quá nhiều cỡ chữ / màu /
radius / bóng, nhiều họ font, dòng chữ quá dài, line-height thấp, căn lề lệch vài px, contrast chữ thật
(tính trên nền hiệu dụng), phân cấp heading sai, icon nhiều cỡ, màu viết cứng thay vì token.

Đây là heuristic có ngưỡng; điểm cao KHÔNG có nghĩa là đẹp, chỉ là không mắc lỗi đo được.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass

from .browser import launch, to_url

JS = r"""() => {
  const vis = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && parseFloat(cs.opacity) > 0.05; };
  const parseRGBA = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(parseFloat);
    return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const blend = (fg, bg) => [0,1,2].map(i => fg[i] * fg[3] + bg[i] * (1 - fg[3])).concat([1]);
  const bgOf = el => { const stack = []; let e = el; while (e) { const cs = getComputedStyle(e); const c = parseRGBA(cs.backgroundColor);
      if (cs.backgroundImage !== 'none') return null;                  // ảnh/gradient: không tính được chắc chắn
      if (c && c[3] > 0) { stack.push(c); if (c[3] >= 1) break; } e = e.parentElement; }
    let base = [255,255,255,1]; for (let i = stack.length - 1; i >= 0; i--) base = blend(stack[i], base); return base; };
  const ratio = (a, b) => { const la = lum(a), lb = lum(b); return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05); };
  const desc = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\s+/).slice(0,2).join('.') : '');
  const fontSizes = {}, weights = {}, textColors = {}, bgColors = {}, radii = {}, shadows = {}, families = {}, spacings = [], iconSizes = {};
  const contrastFails = [], longLines = [], tightLH = [], tinyText = [], lefts = [];
  const all = [...document.querySelectorAll('body *')].filter(vis);
  for (const el of all) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const tag = el.tagName.toLowerCase();
    const bc = parseRGBA(cs.backgroundColor); if (bc && bc[3] > 0.02) bgColors[cs.backgroundColor] = (bgColors[cs.backgroundColor] || 0) + 1;
    const rad = cs.borderTopLeftRadius; if (rad && rad !== '0px' && !rad.includes('%') && parseFloat(rad) < 999) radii[rad] = (radii[rad] || 0) + 1;
    if (cs.boxShadow && cs.boxShadow !== 'none' && !/inset/.test(cs.boxShadow)) shadows[cs.boxShadow] = (shadows[cs.boxShadow] || 0) + 1;
    for (const k of ['paddingTop','paddingRight','paddingBottom','paddingLeft','marginTop','marginBottom','rowGap','columnGap']) {
      const v = parseFloat(cs[k]); if (v > 0 && v < 200) spacings.push({v, k, el: desc(el)}); }
    if ((tag === 'svg' || tag === 'img') && r.width <= 32 && r.height <= 32) { const s = Math.round(r.width) + 'x' + Math.round(r.height); iconSizes[s] = (iconSizes[s] || 0) + 1; }
    const ownText = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!ownText) continue;
    const fs = parseFloat(cs.fontSize);
    fontSizes[Math.round(fs)] = (fontSizes[Math.round(fs)] || 0) + ownText.length;
    weights[cs.fontWeight] = (weights[cs.fontWeight] || 0) + 1;
    textColors[cs.color] = (textColors[cs.color] || 0) + 1;
    const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim().toLowerCase();
    if (!/mono|consolas|courier|menlo/.test(fam) && !['code','kbd','pre','samp'].includes(tag)) families[fam] = (families[fam] || 0) + 1;
    const fg = parseRGBA(cs.color), bg = bgOf(el);
    if (fg && bg) { const c = blend(fg, bg); const rt = ratio(c, bg); const large = fs >= 24 || (fs >= 18.66 && parseInt(cs.fontWeight) >= 700);
      const disabled = el.closest('[disabled],[aria-disabled=true],[aria-busy=true]');
      if (!disabled && rt < (large ? 3 : 4.5)) contrastFails.push({el: desc(el), text: ownText.slice(0, 30), ratio: Math.round(rt * 100) / 100, need: large ? 3 : 4.5}); }
    if (ownText.length > 120 && ['p','li','dd','blockquote','div','span'].includes(tag)) {
      const cpl = r.width / (fs * 0.5); if (cpl > 90) longLines.push({el: desc(el), cpl: Math.round(cpl)});
      const lh = cs.lineHeight === 'normal' ? 1.2 : parseFloat(cs.lineHeight) / fs; if (lh < 1.45) tightLH.push({el: desc(el), lh: Math.round(lh * 100) / 100}); }
    if (fs < 12 && ownText.length > 2) tinyText.push({el: desc(el), size: fs});
    if (['p','h1','h2','h3','h4','li','label'].includes(tag) && r.width > 40) lefts.push(Math.round(r.left * 2) / 2);
  }
  const heads = [...document.querySelectorAll('h1,h2,h3,h4')].filter(vis).map(h => ({lvl: +h.tagName[1], size: parseFloat(getComputedStyle(h).fontSize)}));
  const styles = [...document.querySelectorAll('style')].map(s => s.textContent).join('\n') + '\n' + [...document.querySelectorAll('[style]')].map(e => e.getAttribute('style')).join(';');
  return {fontSizes, weights, textColors, bgColors, radii, shadows, families, spacings, iconSizes, contrastFails, longLines, tightLH, tinyText, lefts, heads,
          styles, vw: document.documentElement.clientWidth, nEls: all.length};
}"""

ALLOWED_OFFGRID = {1, 2, 6, 10, 14}  # hairline, bù viền, nửa bước — chấp nhận


@dataclass
class PolishIssue:
    rule: str
    severity: str  # major | minor
    message: str
    examples: list
    fix: str
    penalty: int


def _top(d: dict, n=8):
    return sorted(d.items(), key=lambda kv: -kv[1])[:n]


def _near_miss_clusters(xs: list[float]) -> list[tuple[float, float]]:
    """Các cặp mép trái lệch nhau 1–6px (gần như thẳng hàng nhưng không thẳng)."""
    vals = sorted(set(xs))
    out = []
    for a, b in zip(vals, vals[1:]):
        if 1.5 <= b - a <= 6 and xs.count(a) >= 2 and xs.count(b) >= 2:
            out.append((a, b))
    return out


HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|hsla?\([^)]*\)")


def hardcoded_colors(css: str) -> list[str]:
    """Màu viết cứng ngoài phần định nghĩa biến (--x: #...)."""
    hits = []
    for line in re.split(r"[;{}]", css):
        line = line.strip()
        if not line or line.startswith("--") or "var(" in line and not HEX_RE.search(line.split("var(")[0]):
            continue
        for m in HEX_RE.findall(line):
            if m.lower() in ("#fff", "#000", "#ffffff", "#000000") and "box-shadow" not in line:
                continue
            hits.append(line[:70])
    return hits


def evaluate(m: dict) -> tuple[int, list[PolishIssue], dict]:
    issues: list[PolishIssue] = []
    add = lambda *a: issues.append(PolishIssue(*a))  # noqa: E731
    total_chars = sum(m["fontSizes"].values()) or 1
    sizes = {int(k): v for k, v in m["fontSizes"].items() if v / total_chars > 0.004}
    if len(sizes) > 9:
        add("type-scale", "major", f"{len(sizes)} cỡ chữ khác nhau", sorted(sizes), "gom về thang token font.size.* (≤ 7 cỡ / màn hình)", 10)
    elif len(sizes) > 7:
        add("type-scale", "minor", f"{len(sizes)} cỡ chữ khác nhau", sorted(sizes), "gom về ≤ 7 cỡ theo font.size.*", 4)
    if len(m["weights"]) > 4:
        add("font-weights", "minor", f"{len(m['weights'])} độ đậm", sorted(m["weights"]), "dùng 2–3 weight (400/500|600/700)", 3)
    fams = [f for f, n in m["families"].items() if n >= 2]
    main_fam = max(m["families"].items(), key=lambda kv: kv[1])[0] if m["families"] else ""
    if main_fam in ("times new roman", "times", "serif", "liberation serif", "dejavu serif"):
        add("default-font", "major", f"font chính là mặc định của trình duyệt ({main_fam})", [], "đặt font.family.sans từ token", 12)
    if len(fams) > 2:
        add("font-families", "major", f"{len(fams)} họ font", fams, "≤ 2 họ font (1 sans + tuỳ chọn 1 display/serif)", 8)
    sp = m["spacings"]
    off = [s for s in sp if round(s["v"]) % 4 and round(s["v"]) not in ALLOWED_OFFGRID and abs(s["v"] - round(s["v"])) < 0.01]
    ratio_off = len(off) / max(len(sp), 1)
    if ratio_off > 0.15:
        add("spacing-grid", "major", f"{ratio_off:.0%} giá trị khoảng cách lệch thang 4px", [f"{o['el']} {o['k']}={o['v']:g}" for o in off[:6]],
            "dùng token space.* (bội 4)", 10)
    elif ratio_off > 0.05:
        add("spacing-grid", "minor", f"{ratio_off:.0%} khoảng cách lệch thang 4px", [f"{o['el']} {o['k']}={o['v']:g}" for o in off[:6]], "dùng token space.*", 4)
    tc = {k: v for k, v in m["textColors"].items() if v >= 2}
    if len(tc) > 7:
        add("text-colors", "minor", f"{len(tc)} màu chữ", [k for k, _ in _top(tc)], "giới hạn ở color.text.{default,muted,subtle,link,inverse} + status", 4)
    bgc = {k: v for k, v in m["bgColors"].items() if v >= 1}
    if len(bgc) > 10:
        add("surface-colors", "minor", f"{len(bgc)} màu nền", [k for k, _ in _top(bgc)], "gom về color.bg.* / color.surface.* / status-bg", 4)
    radii = {k: v for k, v in m["radii"].items() if v >= 2}
    if len(radii) > 5:
        add("radius-family", "minor", f"{len(radii)} bán kính bo góc", sorted(radii, key=lambda x: float(x[:-2])), "1 họ radius ≤ 4 cấp (radius.sm/md/lg/pill)", 4)
    if len(m["shadows"]) > 4:
        add("shadow-family", "minor", f"{len(m['shadows'])} kiểu bóng", list(m["shadows"])[:3], "dùng shadow.1–4", 3)
    if len(m["iconSizes"]) > 3:
        add("icon-sizes", "minor", f"icon {len(m['iconSizes'])} cỡ", list(m["iconSizes"]), "size.icon.sm/md/lg", 3)
    cf = m["contrastFails"]
    if cf:
        add("text-contrast", "major", f"{len(cf)} đoạn chữ thiếu contrast trên nền thật", [f"{c['el']} “{c['text']}” {c['ratio']}:1 < {c['need']}" for c in cf[:6]],
            "đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast`", min(20, 6 + 2 * len(cf)))
    if m["longLines"]:
        add("line-length", "minor", f"{len(m['longLines'])} khối chữ > 90 ký tự/dòng", [f"{x['el']} ~{x['cpl']}" for x in m["longLines"][:4]],
            "max-width ~65–75ch cho đoạn văn", 4)
    if m["tightLH"]:
        add("line-height", "minor", f"{len(m['tightLH'])} đoạn line-height < 1.45", [f"{x['el']} {x['lh']}" for x in m["tightLH"][:4]],
            "font.line-height.vietnamese (1.6) cho body tiếng Việt", 4)
    if m["tinyText"]:
        add("tiny-text", "minor", f"{len(m['tinyText'])} chữ < 12px", [f"{x['el']} {x['size']}px" for x in m["tinyText"][:4]], "tối thiểu 12px (chú thích), 14–16px nội dung", 3)
    nm = _near_miss_clusters(m["lefts"])
    if len(nm) >= 2:
        add("alignment", "minor", f"{len(nm)} cặp mép trái lệch 1–6px", [f"{a}px vs {b}px" for a, b in nm[:4]], "căn về cùng cột lưới / cùng padding container", 5)
    hs = m["heads"]
    if hs:
        h1 = [h for h in hs if h["lvl"] == 1]
        if len(h1) != 1:
            add("heading-h1", "minor", f"{len(h1)} thẻ h1 hiển thị", [], "mỗi trang đúng 1 h1", 2)
        bad = [(a, b) for a in hs for b in hs if a["lvl"] < b["lvl"] and a["size"] + 0.5 < b["size"]]
        if bad:
            add("heading-order", "minor", "heading cấp thấp to hơn cấp cao", [f"h{b['lvl']} {b['size']}px > h{a['lvl']} {a['size']}px" for a, b in bad[:3]],
                "cỡ chữ giảm dần theo cấp heading", 3)
    hc = hardcoded_colors(m.get("styles", ""))
    if len(hc) > 3:
        add("hardcoded-color", "minor", f"{len(hc)} chỗ viết cứng màu trong CSS", hc[:5], "thay bằng var(--color-…) từ token", 5)
    score = max(0, 100 - sum(i.penalty for i in issues))
    stats = {"font_sizes": sorted(sizes), "text_colors": len(tc), "bg_colors": len(bgc), "radii": sorted(radii), "families": fams,
             "spacing_offgrid": round(ratio_off, 3), "elements": m["nEls"]}
    return score, issues, stats


def grade(score: int) -> str:
    return "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 65 else "D"


def measure_page(page) -> dict:
    return page.evaluate(JS)


def check(target: str, viewports=((1280, 800), (390, 844))) -> list[dict]:
    pw, browser = launch()
    out = []
    try:
        for w, h in viewports:
            page = browser.new_page(viewport={"width": w, "height": h})
            page.goto(to_url(target), wait_until="load", timeout=30000)
            page.wait_for_timeout(250)
            score, issues, stats = evaluate(measure_page(page))
            out.append({"viewport": f"{w}x{h}", "score": score, "grade": grade(score), "issues": [asdict(i) for i in issues], "stats": stats})
            page.close()
    finally:
        browser.close()
        pw.stop()
    return out
