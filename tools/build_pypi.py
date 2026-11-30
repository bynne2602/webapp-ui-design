"""Đóng gói bản PyPI có kèm dữ liệu (skill, catalog, token…).

    python tools/build_pypi.py            # → dist-pypi/*.whl, *.tar.gz
    python -m twine upload dist-pypi/*    # đăng (cần tài khoản PyPI)

Dữ liệu được chép tạm vào engine/ui_intel/_home rồi xoá sau khi build.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "engine" / "ui_intel" / "_home"
OUT = ROOT / "dist-pypi"
ITEMS = ["skill", "taxonomy", "schemas", "catalog", "tokens", "references", "adapters", "templates",
         "LICENSE", "LICENSE-CONTENT.md", "CHANGELOG.md"]
_base_skip = shutil.ignore_patterns("__pycache__", "*.pyc")


def SKIP(d, names):
    out = set(_base_skip(d, names))
    if Path(d).resolve() == (ROOT / "references").resolve():
        out.add("media")  # ảnh reference: tải bằng `uid media pull`, không đóng gói
    return out


def main() -> int:
    shutil.rmtree(STAGE, ignore_errors=True)
    STAGE.mkdir(parents=True)
    for it in ITEMS:
        src = ROOT / it
        if src.is_dir():
            shutil.copytree(src, STAGE / it, ignore=SKIP)
        elif src.exists():
            shutil.copy2(src, STAGE / it)
    shutil.rmtree(OUT, ignore_errors=True)
    for d in ROOT.glob("engine/*.egg-info"):
        shutil.rmtree(d, ignore_errors=True)
    try:
        r = subprocess.run([sys.executable, "-m", "build", "--outdir", str(OUT), str(ROOT)])
    finally:
        shutil.rmtree(STAGE, ignore_errors=True)
    if r.returncode == 0:
        for f in sorted(OUT.iterdir()):
            print(f"✓ {f.name}  {f.stat().st_size / 1e6:.1f} MB")
    return r.returncode


if __name__ == "__main__":
    raise SystemExit(main())
