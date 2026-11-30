#!/usr/bin/env python3
"""Chụp màn hình trang web ở nhiều viewport → pipeline/inbox/<batch>/.

    python pipeline/collect/web_capture.py https://localhost:3000 --batch b1 --license own
Kiểm robots.txt trước khi chụp (bỏ qua với localhost / file://). Chụp với reduced-motion.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.robotparser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
VIEWPORTS = {"phone": (390, 844), "tablet": (820, 1180), "desktop": (1280, 800)}
UA = "webapp-ui-design-pipeline/0.1 (+research; respects robots.txt)"


def robots_ok(url: str) -> bool:
    u = urlparse(url)
    if u.scheme == "file" or u.hostname in ("localhost", "127.0.0.1"):
        return True
    rp = urllib.robotparser.RobotFileParser(f"{u.scheme}://{u.netloc}/robots.txt")
    try:
        rp.read()
    except Exception:
        return False  # không đọc được robots → không chụp
    return rp.can_fetch(UA, url)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--batch", required=True)
    ap.add_argument("--license", default="link-only", help="own | CC-BY-4.0 | CC0-1.0 | MIT | link-only | …")
    ap.add_argument("--viewports", default="phone,desktop")
    ap.add_argument("--full-page", action="store_true")
    ap.add_argument("--theme", choices=["light", "dark"], default="light")
    a = ap.parse_args(argv)
    if not robots_ok(a.url):
        print(f"robots.txt không cho phép (hoặc không đọc được): {a.url}", file=sys.stderr)
        return 3
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("cần: pip install playwright (hoặc dùng Chromium có sẵn qua UID_CHROMIUM)", file=sys.stderr)
        return 2
    import os
    out = ROOT / "pipeline" / "inbox" / a.batch
    out.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", urlparse(a.url).netloc + urlparse(a.url).path, flags=re.I).strip("-").lower() or "page"
    exe = os.environ.get("UID_CHROMIUM") or ("/opt/pw-browsers/chromium" if Path("/opt/pw-browsers/chromium").exists() else None)
    with sync_playwright() as pw:
        b = pw.chromium.launch(**({"executable_path": exe} if exe and Path(exe).is_file() else {}))
        for vp in a.viewports.split(","):
            w, h = VIEWPORTS[vp]
            ctx = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce", color_scheme=a.theme,
                                user_agent=UA, device_scale_factor=1)
            pg = ctx.new_page()
            pg.goto(a.url, wait_until="networkidle")
            name = f"{slug}-{vp}-{a.theme}"
            pg.screenshot(path=str(out / f"{name}.png"), full_page=a.full_page)
            (out / f"{name}.html").write_text(pg.content(), encoding="utf-8")
            meta = {"name": name, "file": f"{name}.png", "dom": f"{name}.html", "kind": "full-page" if a.full_page else "screen",
                    "platform": "web", "form_factor": vp, "theme": a.theme, "viewport": {"w": w, "h": h},
                    "source": {"url": a.url, "captured_at": dt.date.today().isoformat(),
                               "capture_method": f"playwright {vp} reducedMotion=reduce", "license": a.license}}
            (out / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"chụp {name}.png")
            ctx.close()
        b.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
