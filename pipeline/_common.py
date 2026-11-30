"""Tiện ích dùng chung cho pipeline (không phụ thuộc engine)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))


def batch_items(batch: Path):
    """Mỗi item = <name>.json (metadata) cạnh ảnh/video cùng tên."""
    for meta in sorted(batch.glob("*.json")):
        yield meta, json.loads(meta.read_text(encoding="utf-8"))


def save(meta: Path, data: dict):
    meta.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
