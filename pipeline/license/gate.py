#!/usr/bin/env python3
"""Cổng license: chặn `unknown`, đánh dấu redistributable theo taxonomy/licenses.yaml, gỡ media nếu không được phân phối."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import ROOT, batch_items, save  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    a = ap.parse_args(argv)
    lic = yaml.safe_load((ROOT / "taxonomy" / "licenses.yaml").read_text(encoding="utf-8"))["values"]
    blocked = 0
    for meta_f, m in batch_items(Path(a.batch)):
        src = m.setdefault("source", {})
        l = src.get("license", "unknown")
        info = lic.get(l)
        if info is None or info.get("blocks_build"):
            m["gate"] = "blocked"; blocked += 1
            print(f"CHẶN {m['name']}: license '{l}'")
        else:
            src["redistributable"] = bool(info["redistributable"])
            m["gate"] = "ok" if info["redistributable"] else "metadata-only"
            print(f"{m['gate']:14s} {m['name']} ({l})")
        save(meta_f, m)
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
