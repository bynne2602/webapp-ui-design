#!/usr/bin/env python3
"""STUB — xuất frame từ file Figma CỦA BẠN thành ảnh reference.

    FIGMA_TOKEN=... python pipeline/collect/import_figma.py <file_key> --node 12:34 --batch f1
Dùng Figma REST API `GET /v1/images/:key?ids=…&format=png`. Chưa test với tài khoản thật trong repo này.
Không import file cộng đồng/thương mại trừ khi license cho phép.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("file_key")
    ap.add_argument("--node", action="append", required=True)
    ap.add_argument("--batch", required=True)
    ap.add_argument("--license", default="own")
    ap.add_argument("--scale", default="2")
    a = ap.parse_args(argv)
    tok = os.environ.get("FIGMA_TOKEN")
    if not tok:
        print("cần biến FIGMA_TOKEN (personal access token, quyền đọc file)", file=sys.stderr)
        return 2
    url = f"https://api.figma.com/v1/images/{a.file_key}?ids={','.join(a.node)}&format=png&scale={a.scale}"
    req = urllib.request.Request(url, headers={"X-Figma-Token": tok})
    imgs = json.load(urllib.request.urlopen(req, timeout=60)).get("images", {})
    out = ROOT / "pipeline" / "inbox" / a.batch
    out.mkdir(parents=True, exist_ok=True)
    for node, src in imgs.items():
        if not src:
            print("không render được", node); continue
        name = f"figma-{a.file_key[:8]}-{node.replace(':', '-')}"
        urllib.request.urlretrieve(src, out / f"{name}.png")
        meta = {"name": name, "file": f"{name}.png", "kind": "screen", "platform": "web", "form_factor": "desktop",
                "source": {"url": f"https://www.figma.com/design/{a.file_key}?node-id={node}", "captured_at": dt.date.today().isoformat(),
                           "capture_method": "figma images api", "license": a.license}}
        (out / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print("xuất", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
