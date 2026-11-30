#!/usr/bin/env python3
"""Lint độ dày nội dung catalog (không phải lỗi schema): nguồn chỉ 'own', thiếu code mẫu, thiếu native, ít state.

    python tools/content_lint.py            # tóm tắt
    python tools/content_lint.py -v         # liệt kê ID
Dùng để chọn entity cần người duyệt/bổ sung; không làm fail CI.
"""
import collections, glob, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
L = collections.defaultdict(list)
for f in sorted(glob.glob(str(ROOT / "catalog/**/*.md"), recursive=True)):
    fm = yaml.safe_load(Path(f).read_text(encoding="utf-8").split("---")[1])
    k, i = fm["kind"], fm["id"]
    src = fm.get("sources") or []
    if all(s.get("type") == "own" for s in src):
        L["nguồn chỉ 'own' (chưa có nguồn ngoài)"].append(i)
    if k in ("component", "pattern") and not fm.get("implementations"):
        L["thiếu code mẫu"].append(i)
    if k == "component" and not fm.get("native_equivalent"):
        L["thiếu native_equivalent"].append(i)
    if k == "component" and len(fm.get("states") or []) < 4:
        L["component < 4 state (có thể hợp lý)"].append(i)
    if fm.get("status") == "draft":
        L["status draft (chưa người duyệt)"].append(i)
for k, v in L.items():
    print(f"{len(v):4d}  {k}")
    if "-v" in sys.argv:
        print("      " + " ".join(v))
