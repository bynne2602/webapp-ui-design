#!/usr/bin/env python3
"""Sinh trang duyệt catalog tĩnh (1 file HTML, mở trực tiếp bằng trình duyệt, không cần server).

    uid build && python tools/catalog-browser/build.py   → dist/catalog-browser/index.html
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(argv=None) -> int:
    src = ROOT / "dist" / "catalog.json"
    if not src.exists():
        print("chưa có dist/catalog.json — chạy `uid build` trước", file=sys.stderr)
        return 2
    data = json.loads(src.read_text(encoding="utf-8"))
    slim = {"entities": data["entities"],
            "references": [{k: r.get(k) for k in ("id", "name", "platform", "components", "patterns", "layouts", "styles", "motion")}
                           for r in data.get("references", [])]}
    blob = json.dumps(slim, ensure_ascii=False).replace("</", "<\\/")
    html = (Path(__file__).with_name("template.html")).read_text(encoding="utf-8").replace("__DATA__", blob)
    out = ROOT / "dist" / "catalog-browser" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({len(html)//1024} KB, {len(slim['entities'])} entity)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
