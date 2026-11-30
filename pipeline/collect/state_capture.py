#!/usr/bin/env python3
"""Chụp các trạng thái UI (hover, focus, mở menu, lỗi form…) theo kịch bản YAML.

states.yaml:
  - name: menu-open
    steps: [{click: "button[aria-haspopup]"}]
  - name: form-error
    steps: [{fill: ["#email", "sai"]}, {click: "button[type=submit]"}]
  - name: focus-first
    steps: [{press: "Tab"}]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from web_capture import UA, VIEWPORTS, robots_ok  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--states", required=True)
    ap.add_argument("--batch", required=True)
    ap.add_argument("--viewport", default="desktop")
    ap.add_argument("--license", default="link-only")
    a = ap.parse_args(argv)
    if not robots_ok(a.url):
        print("robots.txt không cho phép", file=sys.stderr)
        return 3
    from playwright.sync_api import sync_playwright
    states = yaml.safe_load(Path(a.states).read_text(encoding="utf-8"))
    out = ROOT / "pipeline" / "inbox" / a.batch
    out.mkdir(parents=True, exist_ok=True)
    w, h = VIEWPORTS[a.viewport]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for st in states:
            pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce", user_agent=UA)
            pg.goto(a.url, wait_until="networkidle")
            for step in st.get("steps", []):
                (op, arg), = step.items()
                if op == "click": pg.click(arg)
                elif op == "hover": pg.hover(arg)
                elif op == "fill": pg.fill(arg[0], arg[1])
                elif op == "press": pg.keyboard.press(arg)
                elif op == "wait": pg.wait_for_timeout(int(arg))
            pg.wait_for_timeout(150)
            name = f"state-{st['name']}-{a.viewport}"
            pg.screenshot(path=str(out / f"{name}.png"))
            meta = {"name": name, "file": f"{name}.png", "kind": "state", "state": st["name"], "platform": "web",
                    "form_factor": a.viewport, "viewport": {"w": w, "h": h},
                    "source": {"url": a.url, "captured_at": dt.date.today().isoformat(), "capture_method": "playwright state script", "license": a.license}}
            (out / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
            print("chụp", name)
            pg.close()
        b.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
