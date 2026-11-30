#!/usr/bin/env python3
"""Sinh adapter cho các AI tool từ skill/ (nguồn duy nhất).

    uid sync-skill          # ghi file
    uid sync-skill --check  # không ghi; exit 1 nếu file đích lệch nguồn (dùng trong CI)
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill"
BANNER = "GENERATED bởi tools/sync_skill.py từ skill/ — đừng sửa tay, sửa skill/ hoặc adapters/templates/ rồi chạy `uid sync-skill`"


def _section(md: str, title_re: str) -> str:
    """Lấy nội dung một mục '## N. Tiêu đề' của SKILL.md (không kèm tiêu đề)."""
    m = re.search(rf"^## [0-9.]*\s*{title_re}.*?$\n(.*?)(?=^## |\Z)", md, re.M | re.S)
    return m.group(1).strip() if m else ""


def skill_context() -> dict:
    md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    fm = yaml.safe_load(md.split("---", 2)[1])
    wf = _section(md, "Chọn workflow")
    # đường dẫn tương đối repo cho adapter ở gốc
    wf = re.sub(r"`workflows/", "`skill/workflows/", wf)
    rules = re.sub(r"`(references|rules)/", r"`skill/\1/", _section(md, "Luật bắt buộc"))
    return {"name": fm["name"], "description": fm["description"], "rules": rules, "workflows": wf}


def plan() -> dict[Path, bytes]:
    """Trả về {đường_dẫn_đích: nội_dung} cho mọi target."""
    cfg = yaml.safe_load((ROOT / "adapters" / "targets.yaml").read_text(encoding="utf-8"))
    env = Environment(loader=FileSystemLoader(str(ROOT / "adapters" / "templates")), undefined=StrictUndefined,
                      keep_trailing_newline=True, trim_blocks=False, lstrip_blocks=False)
    ctx = skill_context()
    out: dict[Path, bytes] = {}
    for t in cfg["targets"]:
        dest = ROOT / t["out"]
        if t["type"] == "copy":
            for f in sorted(SKILL.rglob("*")):
                if f.is_dir() or f.name.startswith(".") or "__pycache__" in f.parts:
                    continue
                data = f.read_bytes()
                if f.suffix in {".md", ".cmd", ""}:
                    try:
                        text = data.decode("utf-8")
                        for a, b in (t.get("rewrite") or {}).items():
                            text = text.replace(a, b)
                        data = text.encode("utf-8")
                    except UnicodeDecodeError:
                        pass
                out[dest / f.relative_to(SKILL)] = data
            out[dest / ".generated"] = (BANNER + "\n").encode("utf-8")
        elif t["type"] == "render":
            text = env.get_template(t["template"]).render(ctx=ctx, banner=BANNER, target=t)
            text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
            out[dest] = text.encode("utf-8")
        else:
            raise ValueError(f"type không hỗ trợ: {t['type']}")
    return out


def copy_dirs() -> list[Path]:
    cfg = yaml.safe_load((ROOT / "adapters" / "targets.yaml").read_text(encoding="utf-8"))
    return [ROOT / t["out"] for t in cfg["targets"] if t["type"] == "copy"]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="sync_skill")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    files = plan()
    stale: list[str] = []
    for path, data in files.items():
        if not path.exists() or path.read_bytes() != data:
            stale.append(str(path.relative_to(ROOT)))
    # file thừa trong thư mục copy
    extra = []
    for d in copy_dirs():
        if d.exists():
            for f in d.rglob("*"):
                if f.is_file() and f not in files:
                    extra.append(f)
    if a.check:
        for s in stale:
            print(f"lệch: {s}")
        for f in extra:
            print(f"thừa: {f.relative_to(ROOT)}")
        if stale or extra:
            print(f"{len(stale) + len(extra)} file lệch skill/ — chạy `uid sync-skill`")
            return 1
        print(f"ok: {len(files)} file adapter khớp skill/")
        return 0
    for f in extra:
        f.unlink()
    for path, data in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
            if path.name in ("uid",):
                path.chmod(0o755)
    print(f"đã ghi {len(stale)} / {len(files)} file adapter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
