#!/usr/bin/env python3
"""Gợi ý nhãn tự động: palette, theme (từ ảnh) + entity gợi ý (từ DOM đã lưu). Kết quả là GỢI Ý — cần người duyệt."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import batch_items, save  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    a = ap.parse_args(argv)
    from ui_intel.analyze import screenshot
    b = Path(a.batch)
    for meta_f, m in batch_items(b):
        f = b / m["file"]
        sug = {}
        if f.suffix == ".webp":
            r = screenshot.analyze(str(f))
            m.setdefault("palette", [c["hex"] for c in r.get("palette", [])][:6])
            m.setdefault("theme", r.get("theme"))
        if m.get("dom") and (b / m["dom"]).exists():
            from ui_intel.analyze import dom
            d = dom.analyze_html((b / m["dom"]).read_text(encoding="utf-8"))
            pref = {"cmp.": "components", "ptn.": "patterns", "lay.": "layouts", "sty.": "styles", "mot.": "motion"}
            for eid in d.get("entities", []):
                fld = next((f for pf, f in pref.items() if eid.startswith(pf)), None)
                if fld:
                    sug.setdefault(fld, []).append(eid)
        m["suggested"] = sug
        m.setdefault("review_status", "pending")
        save(meta_f, m)
        print("tag", m["name"], {k: v[:4] if isinstance(v, list) else v for k, v in sug.items()} if isinstance(sug, dict) else sug)
    return 0


if __name__ == "__main__":
    sys.exit(main())
