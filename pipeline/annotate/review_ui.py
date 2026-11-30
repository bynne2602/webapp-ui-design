#!/usr/bin/env python3
"""Duyệt nhãn trên terminal: chấp nhận gợi ý, sửa entity, chấm quality 1–5. Quy tắc: annotate/guidelines.md."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import batch_items, save  # noqa: E402

FIELDS = ("components", "patterns", "layouts", "styles", "motion")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    ap.add_argument("--reviewer", required=True, help="tên/handle người duyệt")
    a = ap.parse_args(argv)
    for meta_f, m in batch_items(Path(a.batch)):
        if m.get("review_status") == "reviewed":
            continue
        print(f"\n== {m['name']} ({m.get('platform')}/{m.get('form_factor')}) file: {m['file']}")
        sug = m.get("suggested") or {}
        for f in FIELDS:
            cur = m.get(f) or sug.get(f) or []
            ans = input(f"  {f} [{', '.join(cur)}] (Enter = giữ, '-' = rỗng, hoặc id cách nhau dấu phẩy): ").strip()
            m[f] = [] if ans == "-" else ([x.strip() for x in ans.split(",") if x.strip()] if ans else list(cur))
        q = input("  quality 1–5 [3]: ").strip() or "3"
        m["quality"] = {"score": int(q), "reviewed_by": a.reviewer, "issues": []}
        m["review_status"] = "reviewed"
        save(meta_f, m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
