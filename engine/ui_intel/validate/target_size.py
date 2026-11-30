"""Kiểm tra kích thước vùng chạm: WCAG 2.5.8 (≥ 24×24 CSS px, AA) và mức khuyến nghị cảm ứng (44/48)."""
from __future__ import annotations

from .browser import launch, to_url

JS = """(minPx) => {
  const sel = 'a[href], button, input:not([type=hidden]), select, textarea, [role=button], [role=link], [role=tab], [role=checkbox], [role=switch], [tabindex]:not([tabindex="-1"])';
  const out = [];
  for (const el of document.querySelectorAll(sel)) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'inline' && el.tagName === 'A' && el.closest('p,li')) continue; // link trong đoạn văn được miễn (inline exception)
    if (r.width < minPx || r.height < minPx) out.push({tag: el.tagName.toLowerCase(), text: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 30), w: Math.round(r.width), h: Math.round(r.height)});
  }
  return out;
}"""


def check(target: str, min_px: int = 24, viewport=(390, 844)) -> list[dict]:
    pw, browser = launch()
    try:
        page = browser.new_page(viewport={"width": viewport[0], "height": viewport[1]}, has_touch=True)
        page.goto(to_url(target), wait_until="load", timeout=30000)
        return page.evaluate(JS, min_px)
    finally:
        browser.close()
        pw.stop()


def check_tokens(resolved_tokens: dict) -> list[str]:
    from ..build.tokens_export import dim_num
    issues = []
    t = resolved_tokens
    if "size.target.min" in t and dim_num(t["size.target.min"]["value"]) < 24:
        issues.append("size.target.min < 24px (WCAG 2.5.8)")
    if "size.target.touch" in t and dim_num(t["size.target.touch"]["value"]) < 44:
        issues.append("size.target.touch < 44px (khuyến nghị iOS 44pt / Android 48dp)")
    return issues
