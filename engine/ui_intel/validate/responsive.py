"""uid check responsive: mở trang ở nhiều viewport, phát hiện tràn ngang và phần tử vượt mép."""
from __future__ import annotations

from .browser import launch, to_url

DEFAULT_VIEWPORTS = [(390, 844), (768, 1024), (1280, 800), (1440, 900)]

JS = """() => {
  const vw = document.documentElement.clientWidth;
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const cs = getComputedStyle(el);
    if (cs.position === 'fixed' || cs.visibility === 'hidden') continue;
    let p = el.parentElement, clipped = false;
    while (p) { const s = getComputedStyle(p); if (/(hidden|clip|auto|scroll)/.test(s.overflowX)) { clipped = true; break; } p = p.parentElement; }
    if (!clipped && (r.right > vw + 1 || r.left < -1)) {
      out.push({tag: el.tagName.toLowerCase(), cls: (el.className && el.className.baseVal === undefined ? el.className : '').toString().slice(0,60), right: Math.round(r.right), width: Math.round(r.width)});
    }
    if (out.length > 15) break;
  }
  const small = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (el.childElementCount === 0 && el.textContent.trim().length > 3 && parseFloat(cs.fontSize) < 12 && cs.visibility !== 'hidden') {
      small.push({tag: el.tagName.toLowerCase(), size: cs.fontSize}); if (small.length > 5) break;
    }
  }
  return {scrollWidth: document.documentElement.scrollWidth, vw, overflow: out, smallText: small};
}"""


def check(target: str, viewports=None) -> list[dict]:
    pw, browser = launch()
    results = []
    try:
        for w, h in viewports or DEFAULT_VIEWPORTS:
            page = browser.new_page(viewport={"width": w, "height": h})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(to_url(target), wait_until="load", timeout=30000)
            page.wait_for_timeout(300)
            r = page.evaluate(JS)
            r.update({"viewport": f"{w}x{h}", "js_errors": errors[:5], "ok": r["scrollWidth"] <= r["vw"] + 1 and not errors})
            results.append(r)
            page.close()
    finally:
        browser.close()
        pw.stop()
    return results
