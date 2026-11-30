#!/usr/bin/env python3
"""Ghi item đã duyệt + qua gate vào references/manifests/<manifest>.jsonl, cấp ref-NNNNNN, chép media vào references/media/."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import ROOT, batch_items, save  # noqa: E402

KEEP = ("name", "product", "kind", "surface", "platform", "form_factor", "framework", "industry", "theme", "viewport", "locale",
        "styles", "components", "patterns", "layouts", "motion", "palette", "fonts", "media", "quality", "source")


def next_id() -> int:
    n = 0
    for f in (ROOT / "references" / "manifests").glob("*.jsonl"):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip():
                n = max(n, int(json.loads(line)["id"].split("-")[1]))
    return n + 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    ap.add_argument("--manifest", default="web", help="web | ios | android | desktop | motion")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    b = Path(a.batch)
    nid = next_id()
    man = ROOT / "references" / "manifests" / f"{a.manifest}.jsonl"
    lines = []
    for meta_f, m in batch_items(b):
        if m.get("published") or m.get("review_status") != "reviewed" or m.get("gate") not in ("ok", "metadata-only") or m.get("duplicate_of"):
            print("bỏ qua", m["name"], m.get("review_status"), m.get("gate"), m.get("duplicate_of"))
            continue
        rid = f"ref-{nid:06d}"; nid += 1
        rec = {"id": rid, **{k: m[k] for k in KEEP if k in m}}
        if m["gate"] == "metadata-only":
            rec["media"] = []  # không phân phối media
        elif not a.dry_run:
            for med in rec.get("media", []):
                sha = med["sha256"]
                dst = ROOT / "references" / "media" / sha[:2] / (sha + Path(m["file"]).suffix)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(b / m["file"], dst)
        lines.append(json.dumps(rec, ensure_ascii=False))
        m["published"] = rid
        if not a.dry_run:
            save(meta_f, m)
        print("publish", rid, m["name"])
    if lines and not a.dry_run:
        with man.open("a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(f"→ {man.relative_to(ROOT)} (+{len(lines)}). Chạy `uid validate` rồi `uid build`.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
