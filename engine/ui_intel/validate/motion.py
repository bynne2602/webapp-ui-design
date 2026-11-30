"""Kiểm tra chuyển động có fallback prefers-reduced-motion chưa (tĩnh, trên CSS/JS/HTML)."""
from __future__ import annotations

import re
from pathlib import Path

ANIM_CSS = re.compile(r"(@keyframes|animation\s*:|animation-name\s*:|transition\s*:\s*(?!none)|scroll-behavior\s*:\s*smooth)")
ANIM_JS = re.compile(r"(requestAnimationFrame|\.animate\(|gsap\.|anime\(|lottie|IntersectionObserver)")
REDUCED = re.compile(r"prefers-reduced-motion")


def check_text(text: str, name: str = "") -> list[dict]:
    issues = []
    css_anim = len(ANIM_CSS.findall(text))
    js_anim = len(ANIM_JS.findall(text))
    has_reduced = bool(REDUCED.search(text))
    if (css_anim or js_anim) and not has_reduced:
        issues.append({"entity": "anti.motion-without-reduced-fallback", "severity": "major", "where": name,
                       "message": f"{css_anim} khai báo CSS + {js_anim} lời gọi JS tạo chuyển động nhưng không tôn trọng prefers-reduced-motion"})
    for m in re.finditer(r"(?:animation|transition)[^;{}]*?(\d+(?:\.\d+)?)(ms|s)\b", text):
        ms = float(m.group(1)) * (1000 if m.group(2) == "s" else 1)
        if ms > 1200 and "infinite" not in m.group(0):
            issues.append({"entity": "mot.duration-scale", "severity": "minor", "where": name,
                           "message": f"thời lượng {ms:.0f}ms dài hơn 1200ms — UI phản hồi nên ≤ 500ms"})
            break
    return issues


def check_path(path: Path) -> list[dict]:
    files = [path] if path.is_file() else [f for f in path.rglob("*") if f.suffix in (".css", ".js", ".html", ".jsx", ".tsx", ".vue", ".svelte")]
    combined = ""
    for f in files:
        combined += f.read_text(encoding="utf-8", errors="ignore") + "\n"
    return check_text(combined, str(path))
