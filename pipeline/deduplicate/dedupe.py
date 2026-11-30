#!/usr/bin/env python3
"""Đánh dấu ảnh trùng (dHash Hamming ≤ ngưỡng) trong batch và so với manifest đã publish."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import ROOT, batch_items, save  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    ap.add_argument("--max-distance", type=int, default=6)
    a = ap.parse_args(argv)
    from ui_intel.build.compile import load_references
    from ui_intel.config import paths
    from ui_intel.retrieval.visual import hamming
    known = [(r["id"], m["phash"]) for r in load_references(paths(ROOT)) for m in r.get("media") or [] if m.get("phash")]
    seen: list[tuple[str, str]] = []
    n = 0
    for meta_f, m in batch_items(Path(a.batch)):
        ph = next((x.get("phash") for x in m.get("media") or [] if x.get("phash")), None)
        if not ph:
            continue
        dup = next((rid for rid, h in known + seen if hamming(ph, h) <= a.max_distance), None)
        m["duplicate_of"] = dup
        if dup:
            n += 1; print(f"trùng: {m['name']} ~ {dup}")
        seen.append((m["name"], ph))
        save(meta_f, m)
    print(f"{n} ảnh trùng")
    return 0


if __name__ == "__main__":
    sys.exit(main())
