#!/usr/bin/env python3
"""Scaffold một entity mới từ templates/entity/<kind>.md.

    uid new component quick-action --subdir actions
    python tools/new_entity.py pattern bulk-edit
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="new_entity")
    ap.add_argument("kind")
    ap.add_argument("slug")
    ap.add_argument("--subdir")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--maintainer", default="@bynne2602")
    a = ap.parse_args(argv)

    kinds = yaml.safe_load((ROOT / "taxonomy" / "kinds.yaml").read_text(encoding="utf-8"))
    spec = kinds["kinds"].get(a.kind)
    if not spec:
        print(f"kind không hợp lệ: {a.kind}. Chọn: {', '.join(kinds['kinds'])}", file=sys.stderr)
        return 2
    if not re.match(kinds["slug_pattern"], a.slug):
        print(f"slug '{a.slug}' phải khớp {kinds['slug_pattern']} (chữ thường, gạch nối)", file=sys.stderr)
        return 2
    subdirs = spec.get("subdirs")
    if subdirs and a.subdir not in subdirs:
        print(f"{a.kind} cần --subdir thuộc: {', '.join(subdirs)}", file=sys.stderr)
        return 2
    eid = spec["prefix"] + a.slug
    folder = ROOT / "catalog" / spec["dir"] / (a.subdir or "")
    dest = folder / f"{eid}.md"
    if dest.exists() and not a.force:
        print(f"đã tồn tại: {dest.relative_to(ROOT)} (dùng --force để ghi đè)", file=sys.stderr)
        return 1
    tpl = (ROOT / "templates" / "entity" / f"{a.kind}.md").read_text(encoding="utf-8")
    name = a.slug.replace("-", " ").title()
    text = (tpl.replace("{{id}}", eid).replace("{{kind}}", a.kind).replace("{{name}}", name)
               .replace("{{date}}", dt.date.today().isoformat()).replace("{{maintainer}}", a.maintainer))
    folder.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    print(f"tạo {dest.relative_to(ROOT)} — điền các mục TODO rồi chạy `uid validate`")
    return 0


if __name__ in ("__main__",):
    sys.exit(main())
