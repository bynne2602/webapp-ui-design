"""Đọc nguồn sự thật: entity .md (YAML frontmatter + body), .jsonl, .yaml, .json."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Iterator

import yaml

FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.S)


class LoadError(ValueError):
    pass


def split_frontmatter(text: str) -> tuple[dict, str]:
    text = text.lstrip("﻿")
    m = FM_RE.match(text)
    if not m:
        raise LoadError("thiếu YAML frontmatter (--- ... ---)")
    data = yaml.safe_load(m.group(1)) or {}
    if not isinstance(data, dict):
        raise LoadError("frontmatter phải là mapping")
    return data, m.group(2)


def _jsonable(v):
    """YAML có thể sinh date; chuẩn hóa về string để JSON Schema kiểm."""
    import datetime as _dt
    if isinstance(v, (_dt.date, _dt.datetime)):
        return v.isoformat()[:10]
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_jsonable(x) for x in v]
    return v


def load_entity_file(path: Path) -> tuple[dict, str]:
    data, body = split_frontmatter(path.read_text(encoding="utf-8"))
    return _jsonable(data), body


def iter_entity_files(catalog_dir: Path) -> Iterator[Path]:
    yield from sorted(p for p in catalog_dir.rglob("*.md") if not p.name.startswith(("_", "README")))


def load_yaml(path: Path):
    return _jsonable(yaml.safe_load(path.read_text(encoding="utf-8")))


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def iter_jsonl(path: Path) -> Iterator[tuple[int, dict]]:
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("//"):
            continue
        yield i, json.loads(line)


def body_sections(body: str) -> dict[str, str]:
    """Tách body theo heading '## '."""
    out: dict[str, str] = {}
    cur = "_intro"
    buf: list[str] = []
    for line in body.splitlines():
        if line.startswith("## "):
            out[cur] = "\n".join(buf).strip()
            cur, buf = line[3:].strip(), []
        else:
            buf.append(line)
    out[cur] = "\n".join(buf).strip()
    return {k: v for k, v in out.items() if v or k != "_intro"}
