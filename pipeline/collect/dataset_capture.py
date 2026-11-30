#!/usr/bin/env python3
"""Chụp + đo hàng loạt site thật cho dataset (chạy trên máy có mạng).

    python dataset_capture.py sites.csv --out out --workers 3
    python dataset_capture.py sites.csv --out out --only linear.app      # chạy lại một site

Mỗi site → out/<slug>/
    desktop.jpg        1440×900, màn đầu
    desktop-full.jpg   cả trang (cắt ở 7000px CSS)
    phone.jpg          390×844 @2x, màn đầu
    phone-full.jpg     cả trang (cắt ở 6000px CSS)
    metrics.json       font, cỡ chữ, màu theo diện tích, gradient/neon, layout, component, thư viện
và một dòng trong out/index.jsonl. Chạy lại sẽ bỏ qua site đã xong (có done.json).

Luật: kiểm robots.txt trước (UA trung thực, không giả trình duyệt), không đăng nhập, không bấm gì
(banner cookie giữ nguyên như người dùng thấy), không lưu HTML. Ảnh là của chủ site: chỉ dùng
để nghiên cứu nội bộ, KHÔNG phân phối lại (redistributable=false).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
import traceback
import urllib.request
import urllib.robotparser
from multiprocessing import Pool
from pathlib import Path
from urllib.parse import urlparse

UA = "webapp-ui-design-dataset/1.0 (UI research; respects robots.txt)"
ROBOTS_UA = "webapp-ui-design-dataset"
DESKTOP = {"width": 1440, "height": 900}
PHONE = {"width": 390, "height": 844}
MAX_H = {"desktop": 7000, "phone": 6000}

METRICS_JS = r"""
() => {
  const vis = e => { const s = getComputedStyle(e); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return false;
                     const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
                       return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const hex = o => !o ? '#000000' : '#' + [o.r, o.g, o.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const bgOf = e => { for (let n = e; n; n = n.parentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.5) return hex(c); } return '#ffffff'; };
  const add = (m, k, v) => { m[k] = (m[k] || 0) + v; };
  // bóng "phát sáng": màu bão hoà (không xám/đen), độ mờ đáng kể, blur >= 8px
  const isGlow = sh => (sh.match(/rgba?\([^)]+\)[^,]*/g) || []).some(part => {
      const c = parse(part); if (!c || c.a < 0.25) return false;
      const mx = Math.max(c.r, c.g, c.b), mn = Math.min(c.r, c.g, c.b); if (mx < 60) return false;
      const sat = (mx - mn) / mx; const nums = (part.replace(/rgba?\([^)]+\)/, '').match(/-?[\d.]+px/g) || []).map(parseFloat);
      return sat > 0.45 && (nums[2] || 0) >= 8; });
  const docH = Math.max(document.documentElement.scrollHeight, 1), W = innerWidth;
  const fonts = {}, sizes = {}, weights = {}, textColors = {}, bgColors = {}, pairs = {}, radii = {}, btn = {};
  let gradArea = 0, gradCount = 0, shadowCount = 0, glowCount = 0, textGlow = 0, blurCount = 0, gradText = 0, gridCount = 0, flexCount = 0;
  const all = [...document.querySelectorAll('body *')].slice(0, 6000);
  for (const e of all) {
    if (!vis(e)) continue;
    const s = getComputedStyle(e), r = e.getBoundingClientRect(), area = r.width * r.height;
    if (s.display.includes('grid')) gridCount++; if (s.display.includes('flex')) flexCount++;
    const bg = parse(s.backgroundColor);
    if (bg && bg.a > 0.5 && area > 2000) add(bgColors, hex(bg), area);
    if (/gradient/.test(s.backgroundImage) && area > 4000) { gradCount++; gradArea += area; }
    if (s.boxShadow && s.boxShadow !== 'none') { shadowCount++; if (isGlow(s.boxShadow)) glowCount++; }
    if (s.textShadow && s.textShadow !== 'none' && isGlow(s.textShadow)) textGlow++;
    if ((s.backdropFilter && s.backdropFilter !== 'none') || (s.webkitBackdropFilter && s.webkitBackdropFilter !== 'none')) blurCount++;
    if (/gradient/.test(s.backgroundImage) && /text/.test(s.webkitBackgroundClip || s.backgroundClip || '')) gradText++;
    const isBtn = e.matches('button, a[class*=btn], a[class*=button], [role=button], input[type=submit]');
    if (isBtn && area < 40000) { const br = s.borderTopLeftRadius; add(radii, br, 1); if (bg && bg.a > 0.5) add(btn, hex(bg) + ' on ' + hex(parse(getComputedStyle(e).color)), 1); }
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (own) {
      const ta = Math.min(area, 400000), fam = s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
      add(fonts, fam, ta); add(sizes, Math.round(parseFloat(s.fontSize)), ta); add(weights, s.fontWeight, ta);
      const tc = parse(s.color); if (tc) { add(textColors, hex(tc), ta); add(pairs, hex(tc) + ' on ' + bgOf(e), ta); }
    }
  }
  const top = (m, n) => Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n).map(([k, v]) => [k, Math.round(v)]);
  const fixed = [...document.querySelectorAll('body *')].filter(e => { const p = getComputedStyle(e).position; return (p === 'fixed' || p === 'sticky') && vis(e); })
                 .map(e => { const r = e.getBoundingClientRect(); return {tag: e.tagName.toLowerCase(), pos: getComputedStyle(e).position, top: Math.round(r.top), h: Math.round(r.height), w: Math.round(r.width)}; })
                 .filter(x => x.w > W * 0.5).slice(0, 8);
  const header = document.querySelector('header, [role=banner]');
  const navLinks = header ? [...header.querySelectorAll('a, button')].filter(vis).length : 0;
  const sections = [...document.querySelectorAll('main > *, body > section, main section, body > div > section')].filter(e => vis(e) && e.getBoundingClientRect().height > 180).length;
  const widest = Math.max(0, ...[...document.querySelectorAll('p, h1, h2, h3, li')].filter(vis).map(e => e.getBoundingClientRect().width));
  let reduced = false, darkScheme = false, keyframes = 0, cssVars = 0;
  for (const sh of document.styleSheets) { let rules; try { rules = sh.cssRules; } catch (_) { continue; }
    for (const r of rules) { const t = r.cssText || ''; if (t.includes('prefers-reduced-motion')) reduced = true; if (t.includes('prefers-color-scheme')) darkScheme = true;
                             if (r.type === 7) keyframes++; if (r.style) for (let i = 0; i < r.style.length; i++) { const p = r.style[i]; if (typeof p === 'string' && p.startsWith('--')) cssVars++; } } }
  const html = document.documentElement, cls = (document.body.className + ' ' + html.className);
  const libs = {
    gsap: !!window.gsap, lenis: !!(window.Lenis || document.querySelector('.lenis, html.lenis')), locomotive: !!document.querySelector('[data-scroll-container]'),
    nextjs: !!(window.__NEXT_DATA__ || document.querySelector('#__next, script[src*="/_next/"]')), nuxt: !!window.__NUXT__, gatsby: !!document.querySelector('#___gatsby'),
    webflow: !!html.getAttribute('data-wf-page'), framer: !!document.querySelector('[data-framer-name], [data-framer-component-type]'),
    shopify: !!window.Shopify, wordpress: !!document.querySelector('link[href*="wp-content"], script[src*="wp-content"]'),
    tailwind: /\b(md|lg):[a-z]/.test(document.body.innerHTML.slice(0, 200000)), threejs: !!document.querySelector('canvas') && !!window.THREE,
    swiper: !!document.querySelector('.swiper, .swiper-container'), slick: !!document.querySelector('.slick-slider'), splide: !!document.querySelector('.splide'),
    lottie: !!document.querySelector('lottie-player, dotlottie-player, [class*=lottie]'),
  };
  const txt = (document.body.innerText || '').toLowerCase();
  const comp = {
    forms: document.forms.length, inputs: [...document.querySelectorAll('input:not([type=hidden]), select, textarea')].filter(vis).length,
    search: !!document.querySelector('input[type=search], [role=search], input[name*=search i], input[placeholder*=search i], input[placeholder*="tìm" i]'),
    video: document.querySelectorAll('video').length, iframes: document.querySelectorAll('iframe').length, canvas: document.querySelectorAll('canvas').length,
    dialogs_open: [...document.querySelectorAll('dialog[open], [role=dialog], [aria-modal=true]')].filter(vis).length,
    cookie_banner: /cookie|consent|chấp nhận/.test([...document.querySelectorAll('body *')].filter(e => { const p = getComputedStyle(e).position; return (p === 'fixed' || p === 'sticky') && vis(e); }).map(e => e.innerText || '').join(' ').toLowerCase().slice(0, 4000)),
    carousel: !!document.querySelector('[class*=carousel i], [class*=slider i], [aria-roledescription=carousel], .swiper, .splide, .slick-slider'),
    accordion: document.querySelectorAll('details, [aria-expanded]').length, tables: document.querySelectorAll('table').length,
    footer_links: (document.querySelector('footer') ? document.querySelector('footer').querySelectorAll('a').length : 0),
    footer_newsletter: !!(document.querySelector('footer input[type=email]')),
    chat_widget: !!document.querySelector('iframe[src*=intercom], iframe[title*=chat i], [id*=intercom], [class*=chat-widget i], #fb-root, [class*=zalo]'),
    price_text: /(\$|€|£|₫|vnđ|vnd)\s?\d|\d[\d.,]*\s?(₫|đ|vnđ)/.test(txt),
  };
  return {
    title: document.title, lang: html.lang || '', description: (document.querySelector('meta[name=description]') || {}).content || '',
    h1: [...document.querySelectorAll('h1')].map(e => e.innerText.trim()).filter(Boolean).slice(0, 2),
    h2: [...document.querySelectorAll('h2')].map(e => e.innerText.trim().slice(0, 90)).filter(Boolean).slice(0, 14),
    page: {height: docH, width: W, sections, widest_text: Math.round(widest), grid: gridCount, flex: flexCount, shadows: shadowCount},
    type: {fonts: top(fonts, 6), sizes: top(sizes, 14), weights: top(weights, 6)},
    color: {text: top(textColors, 10), backgrounds: top(bgColors, 12), pairs: top(pairs, 12), buttons: top(btn, 8),
            gradient_count: gradCount, gradient_text: gradText, glow_shadows: glowCount, text_glow: textGlow, backdrop_blur: blurCount, gradient_area_ratio: +(gradArea / (W * docH)).toFixed(3)},
    shape: {button_radius: top(radii, 5)},
    layout: {fixed_or_sticky: fixed, header_links: navLinks},
    components: comp, libs, css: {reduced_motion: reduced, dark_scheme: darkScheme, keyframes, css_vars: cssVars},
  };
}
"""


def slug_of(url: str) -> str:
    u = urlparse(url)
    return re.sub(r"[^a-z0-9]+", "-", (u.netloc.replace("www.", "") + u.path).lower()).strip("-")


def robots(url: str) -> tuple[bool, str]:
    u = urlparse(url)
    if u.scheme == "file":
        return True, "file cục bộ (thử nghiệm)"
    rurl = f"{u.scheme}://{u.netloc}/robots.txt"
    try:
        req = urllib.request.Request(rurl, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read(500_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return True, "robots.txt không có (404) → được phép"
        return False, f"robots.txt lỗi HTTP {e.code} → không chụp"
    except Exception as e:  # noqa: BLE001
        return False, f"không đọc được robots.txt ({type(e).__name__}) → không chụp"
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(body.splitlines())
    ok = rp.can_fetch(ROBOTS_UA, url)
    return ok, "robots.txt cho phép" if ok else "robots.txt không cho phép"


def settle(page):
    """Cuộn hết trang để ảnh lazy-load và hiệu ứng hiện-khi-cuộn chạy, rồi về đầu."""
    h = page.evaluate("document.documentElement.scrollHeight")
    y, step = 0, 700
    while y < min(h, 12000):
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(180)
        y += step
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(1200)


def shoot(page, path, kind, full):
    if not full:
        page.screenshot(path=str(path), type="jpeg", quality=80)
        return
    h = min(page.evaluate("document.documentElement.scrollHeight"), MAX_H[kind])
    w = page.viewport_size["width"]
    page.screenshot(path=str(path), type="jpeg", quality=72, full_page=True, clip={"x": 0, "y": 0, "width": w, "height": h})


def capture(args):
    row, out, browser_path = args
    from playwright.sync_api import sync_playwright
    url = row["url"].strip()
    slug = slug_of(url)
    d = out / slug
    if (d / "done.json").exists():
        return json.loads((d / "done.json").read_text(encoding="utf-8"))
    d.mkdir(parents=True, exist_ok=True)
    rec = {"slug": slug, "url": url, "industry": row.get("industry", ""), "locale": row.get("locale", ""),
           "captured_at": dt.datetime.now().isoformat(timespec="seconds"), "files": [], "status": "ok", "notes": []}
    ok, why = robots(url)
    rec["robots"] = why
    if not ok:
        rec["status"] = "skipped-robots"
        (d / "done.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        return rec
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(**({"executable_path": browser_path} if browser_path else {}))
            for kind, vp, extra in (("desktop", DESKTOP, {}), ("phone", PHONE, {"is_mobile": True, "has_touch": True, "device_scale_factor": 2})):
                ctx = b.new_context(viewport=vp, user_agent=UA, locale="vi-VN" if row.get("locale") == "vi" else "en-US", **extra)
                pg = ctx.new_page()
                t0 = time.time()
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                try:
                    pg.wait_for_load_state("networkidle", timeout=12000)
                except Exception:  # noqa: BLE001
                    rec["notes"].append(f"{kind}: networkidle quá 12s")
                rec[f"{kind}_status"] = resp.status if resp else None
                rec[f"{kind}_final_url"] = pg.url
                rec[f"{kind}_load_s"] = round(time.time() - t0, 1)
                shoot(pg, d / f"{kind}.jpg", kind, False)
                settle(pg)
                shoot(pg, d / f"{kind}-full.jpg", kind, True)
                rec["files"] += [f"{kind}.jpg", f"{kind}-full.jpg"]
                m = pg.evaluate(METRICS_JS)
                (d / f"metrics-{kind}.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
                rec["files"].append(f"metrics-{kind}.json")
                if kind == "desktop":
                    # thử chế độ tối của hệ thống: site có đổi màu theo prefers-color-scheme không
                    pg.emulate_media(color_scheme="dark")
                    pg.wait_for_timeout(600)
                    shoot(pg, d / "desktop-dark.jpg", kind, False)
                    rec["files"].append("desktop-dark.jpg")
                ctx.close()
            b.close()
        if rec.get("desktop_status") and rec["desktop_status"] >= 400:
            rec["status"] = f"http-{rec['desktop_status']}"
    except Exception as e:  # noqa: BLE001
        rec["status"] = "error"
        rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        (d / "error.txt").write_text(traceback.format_exc(), encoding="utf-8")
    (d / "done.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("sites")
    ap.add_argument("--out", default="out")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--only", default="")
    ap.add_argument("--browser", default="", help="đường dẫn Chromium (mặc định: của Playwright)")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(a.sites, encoding="utf-8")))
    if a.only:
        rows = [r for r in rows if a.only in r["url"]]
        for r in rows:
            p = out / slug_of(r["url"]) / "done.json"
            if p.exists():
                p.unlink()
    jobs = [(r, out, a.browser or None) for r in rows]
    t0 = time.time()
    with Pool(a.workers) as pool, open(out / "index.jsonl", "a", encoding="utf-8") as idx:
        for i, rec in enumerate(pool.imap_unordered(capture, jobs), 1):
            idx.write(json.dumps(rec, ensure_ascii=False) + "\n")
            idx.flush()
            print(f"[{i}/{len(jobs)}] {rec['status']:16s} {rec['url']}  ({int(time.time() - t0)}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
