#!/usr/bin/env python3
"""Chuẩn hoá batch: ảnh → webp (q=82, tối đa 2560px), tính sha256 + dHash, ghi vào metadata."""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import batch_items, save  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    a = ap.parse_args(argv)
    from PIL import Image
    from ui_intel.retrieval.visual import dhash
    b = Path(a.batch)
    for meta_f, m in batch_items(b):
        src = b / m["file"]
        if src.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            img = Image.open(src)
            if max(img.size) > 2560:
                img.thumbnail((2560, 2560))
            dst = src.with_suffix(".webp")
            img.convert("RGB").save(dst, "WEBP", quality=82, method=6)
            if dst != src:
                src.unlink()
            sha = hashlib.sha256(dst.read_bytes()).hexdigest()
            m.update(file=dst.name, media=[{"type": "image", "sha256": sha, "phash": dhash(dst), "w": img.width, "h": img.height,
                                            "uri": f"sha256/{sha[:2]}/{sha}.webp"}])
        else:
            sha = hashlib.sha256(src.read_bytes()).hexdigest()
            m.update(media=[{"type": "video", "sha256": sha, "uri": f"sha256/{sha[:2]}/{sha}{src.suffix}"}])
        save(meta_f, m)
        print("normalize", m["file"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
