#!/usr/bin/env python3
"""Quay video tương tác (webm) bằng Playwright để làm reference motion.

    python pipeline/collect/motion_capture.py http://localhost:3000 --batch m1 --click "button.open-sheet"
Giới hạn hiện tại: chỉ quay; chưa tách keyframe / đo duration-easing tự động (xem uid analyze motion — mới đọc metadata).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from web_capture import UA, VIEWPORTS, robots_ok  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--batch", required=True)
    ap.add_argument("--click", action="append", default=[])
    ap.add_argument("--scroll", type=int, default=0, help="cuộn N px sau khi tải")
    ap.add_argument("--viewport", default="phone")
    ap.add_argument("--license", default="link-only")
    a = ap.parse_args(argv)
    if not robots_ok(a.url):
        print("robots.txt không cho phép", file=sys.stderr)
        return 3
    from playwright.sync_api import sync_playwright
    out = ROOT / "pipeline" / "inbox" / a.batch
    out.mkdir(parents=True, exist_ok=True)
    w, h = VIEWPORTS[a.viewport]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": w, "height": h}, record_video_dir=str(out), record_video_size={"width": w, "height": h}, user_agent=UA)
        pg = ctx.new_page()
        pg.goto(a.url, wait_until="networkidle")
        pg.wait_for_timeout(500)
        for sel in a.click:
            pg.click(sel); pg.wait_for_timeout(900)
        if a.scroll:
            pg.mouse.wheel(0, a.scroll); pg.wait_for_timeout(1200)
        vid = pg.video.path()
        ctx.close(); b.close()
    name = f"motion-{Path(vid).stem}"
    Path(vid).rename(out / f"{name}.webm")
    meta = {"name": name, "file": f"{name}.webm", "kind": "motion", "platform": "web", "form_factor": a.viewport,
            "interaction": {"click": a.click, "scroll": a.scroll},
            "source": {"url": a.url, "captured_at": dt.date.today().isoformat(), "capture_method": "playwright video", "license": a.license}}
    (out / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("quay", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
