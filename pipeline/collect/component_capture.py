#!/usr/bin/env python3
"""Tách component từ site thật để làm dataset theo từng loại (button, navbar, hero, form, pricing…).

    python component_capture.py ../sites/dataset-v2.csv --out comp-out --workers 4
    python component_capture.py ../sites/dataset-v2.csv --out comp-out --only stripe.com

Mỗi site:
  1. Kiểm robots.txt cho từng URL (UA trung thực). Bị chặn thì bỏ qua, ghi lý do.
  2. Trang chủ ở 3 khung: desktop 1440×900, tablet 820×1180, phone 390×844 (cảm ứng).
     Tìm thêm tối đa 3 trang cùng domain: bảng giá, đăng ký/đăng nhập, liên hệ/sản phẩm (desktop + phone).
  3. Mỗi khung: chạy component_js.js → danh sách component + số đo, cắt ảnh từng component.
  4. Trang chủ desktop thêm một lần với prefers-color-scheme: dark để đo site có hỗ trợ chế độ tối không.

Ra: <out>/<slug>/components.json, ảnh cắt <out>/<slug>/<page>-<viewport>/<id>.jpg, và <out>/components.jsonl
(một dòng mỗi component, không kèm ảnh). Ảnh là của chủ site: chỉ nghiên cứu nội bộ, không phân phối lại.
Không đăng nhập, không bấm, không điền form, không lưu HTML hay đoạn văn.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
import traceback
from multiprocessing import Pool
from pathlib import Path
from urllib.parse import urljoin, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dataset_capture import UA, robots, settle, slug_of  # noqa: E402

JS = (Path(__file__).resolve().parent / "component_js.js").read_text(encoding="utf-8")
VIEWPORTS = {
    "desktop": ({"width": 1440, "height": 900}, {}),
    "tablet": ({"width": 820, "height": 1180}, {"is_mobile": True, "has_touch": True, "device_scale_factor": 1}),
    "phone": ({"width": 390, "height": 844}, {"is_mobile": True, "has_touch": True, "device_scale_factor": 2}),
}
EXTRA = [  # (tên trang, regex đường dẫn hoặc chữ trên link)
    ("pricing", r"pricing|plans|price|bang-gia|bảng giá|goi-cuoc|gói|bieu-phi|phi-dich-vu"),
    ("signup", r"sign-?up|register|join|get-started|start|dang-ky|đăng ký|create-account|login|sign-?in|dang-nhap|đăng nhập"),
    ("contact", r"contact|lien-he|liên hệ|support|ho-tro|demo|quote|bao-gia"),
    ("product", r"product|shop|store|collections?|san-pham|sản phẩm|danh-muc|features|tinh-nang|menu|rooms|cars|models"),
]
MAX_CROP_H = 1400


def find_links(page, base):
    links = page.evaluate("""() => [...document.querySelectorAll('a[href]')].map(a => [a.href, (a.innerText || '').trim().slice(0, 40).toLowerCase()])""")
    host = urlparse(base).netloc
    picked = {}
    for href, text in links:
        u = urlparse(href)
        if u.netloc != host or u.scheme not in ("http", "https") or u.path in ("", "/"):
            continue
        clean = f"{u.scheme}://{u.netloc}{u.path}"
        for name, rx in EXTRA:
            if name not in picked and (re.search(rx, u.path.lower()) or re.search(rx, text)):
                picked[name] = clean
                break
    return [(k, v) for k, v in picked.items()][:3]


def crop(page, comps, folder: Path, quality: int):
    folder.mkdir(parents=True, exist_ok=True)
    doc_h = page.evaluate("document.documentElement.scrollHeight")
    w = page.viewport_size["width"]
    files = 0
    for c in comps:
        b = c["box"]
        x, y = max(0, b["x"]), max(0, b["y"])
        cw, ch = min(b["w"], w - x), min(b["h"], MAX_CROP_H, doc_h - y)
        if cw < 8 or ch < 8:
            continue
        try:
            page.screenshot(path=str(folder / f"{c['id']}.jpg"), type="jpeg", quality=quality, full_page=True,
                            clip={"x": x, "y": y, "width": cw, "height": ch})
            c["crop"] = f"{folder.name}/{c['id']}.jpg"
            files += 1
        except Exception as e:  # noqa: BLE001
            c["crop_error"] = type(e).__name__
    return files


def run_view(b, url, kind, locale, d: Path, page_name, quality, crops=True, scheme="light"):
    vp, extra = VIEWPORTS[kind]
    ctx = b.new_context(viewport=vp, user_agent=UA, locale=locale, color_scheme=scheme, **extra)
    pg = ctx.new_page()
    try:
        t0 = time.time()
        resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
        try:
            pg.wait_for_load_state("networkidle", timeout=10000)
        except Exception:  # noqa: BLE001
            pass
        status = resp.status if resp else None
        if scheme == "dark":
            pg.wait_for_timeout(800)
            theme = pg.evaluate(JS, {"maxPerType": 0})["theme"]
            return {"status": status, "theme": theme}, pg, ctx
        settle(pg)
        res = pg.evaluate(JS, {"maxPerType": 12})
        res["status"] = status
        res["final_url"] = pg.url
        res["load_s"] = round(time.time() - t0, 1)
        if crops and status and status < 400:
            res["crops"] = crop(pg, res["components"], d / f"{page_name}-{kind}", quality)
        return res, pg, ctx
    except Exception:
        ctx.close()
        raise


def capture(args):
    row, out, browser_path, quality, crops = args
    from playwright.sync_api import sync_playwright
    url = row["url"].strip()
    slug = slug_of(url)
    d = out / slug
    if (d / "components.json").exists():
        return json.loads((d / "components.json").read_text(encoding="utf-8"))["summary"]
    d.mkdir(parents=True, exist_ok=True)
    locale = "vi-VN" if row.get("locale") == "vi" else "en-US"
    rec = {"slug": slug, "url": url, "industry": row.get("industry", ""), "locale": row.get("locale", ""),
           "captured_at": dt.datetime.now().isoformat(timespec="seconds"), "pages": [], "status": "ok", "skipped": []}
    ok, why = robots(url)
    rec["robots"] = why
    if not ok:
        rec["status"] = "skipped-robots"
        summary = {k: rec[k] for k in ("slug", "url", "industry", "locale", "status", "robots")}
        (d / "components.json").write_text(json.dumps({"summary": summary, **rec}, ensure_ascii=False), encoding="utf-8")
        return summary
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(**({"executable_path": browser_path} if browser_path else {}))
            extra_pages = []
            for kind in ("desktop", "tablet", "phone"):
                res, pg, ctx = run_view(b, url, kind, locale, d, "home", quality, crops)
                if kind == "desktop":
                    extra_pages = find_links(pg, pg.url)
                ctx.close()
                rec["pages"].append({"page": "home", "viewport": kind, "url": url, **res})
                if kind == "desktop" and res.get("status") and res["status"] >= 400:
                    rec["status"] = f"http-{res['status']}"
                    break
            if rec["status"] == "ok":
                dres, _, ctx = run_view(b, url, "desktop", locale, d, "home", quality, False, scheme="dark")
                ctx.close()
                light = rec["pages"][0]["theme"]
                rec["dark_scheme"] = {"light_bg": light["bg"], "dark_bg": dres["theme"]["bg"], "follows_system": light["bg"] != dres["theme"]["bg"],
                                      "toggle": light["toggle"], "meta_color_scheme": light["meta_color_scheme"]}
                for name, purl in extra_pages:
                    okp, whyp = robots(purl)
                    if not okp:
                        rec["skipped"].append({"page": name, "url": purl, "why": whyp})
                        continue
                    for kind in ("desktop", "phone"):
                        try:
                            res, _, ctx = run_view(b, purl, kind, locale, d, name, quality, crops)
                            ctx.close()
                            rec["pages"].append({"page": name, "viewport": kind, "url": purl, **res})
                        except Exception as e:  # noqa: BLE001
                            rec["skipped"].append({"page": name, "url": purl, "why": f"{type(e).__name__}: {str(e)[:120]}"})
                        time.sleep(1.0)
            b.close()
    except Exception as e:  # noqa: BLE001
        rec["status"] = "error"
        rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        (d / "error.txt").write_text(traceback.format_exc(), encoding="utf-8")
    counts = {}
    for p in rec["pages"]:
        for k, v in (p.get("counts") or {}).items():
            counts[k] = counts.get(k, 0) + v
    summary = {k: rec.get(k) for k in ("slug", "url", "industry", "locale", "status", "robots")}
    summary["pages"] = len(rec["pages"])
    summary["counts"] = counts
    rec["summary"] = summary
    (d / "components.json").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
    return summary


def export_jsonl(out: Path):
    """Gộp mọi component thành một file (không ảnh) để phân tích."""
    n = 0
    with open(out / "components.jsonl", "w", encoding="utf-8") as f:
        for cj in sorted(out.glob("*/components.json")):
            rec = json.loads(cj.read_text(encoding="utf-8"))
            for p in rec.get("pages", []):
                for c in p.get("components", []):
                    f.write(json.dumps({"site": rec["url"], "industry": rec["industry"], "locale": rec["locale"], "page": p["page"],
                                        "viewport": p["viewport"], **c}, ensure_ascii=False) + "\n")
                    n += 1
    with open(out / "sites-components.jsonl", "w", encoding="utf-8") as f:
        for cj in sorted(out.glob("*/components.json")):
            rec = json.loads(cj.read_text(encoding="utf-8"))
            f.write(json.dumps({"url": rec["url"], "industry": rec["industry"], "locale": rec["locale"], "status": rec["status"],
                                "robots": rec.get("robots"), "skipped": rec.get("skipped", []), "dark_scheme": rec.get("dark_scheme"),
                                "responsive": [{"page": p["page"], "viewport": p["viewport"], **(p.get("responsive") or {})} for p in rec.get("pages", [])],
                                "themes": [p.get("theme") for p in rec.get("pages", [])[:1]]}, ensure_ascii=False) + "\n")
    return n


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("sites")
    ap.add_argument("--out", default="comp-out")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--quality", type=int, default=70)
    ap.add_argument("--no-crops", action="store_true")
    ap.add_argument("--export-only", action="store_true")
    ap.add_argument("--browser", default="")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if not a.export_only:
        rows = list(csv.DictReader(open(a.sites, encoding="utf-8")))
        if a.only:
            rows = [r for r in rows if a.only in r["url"]]
            for r in rows:
                p = out / slug_of(r["url"]) / "components.json"
                if p.exists():
                    p.unlink()
        jobs = [(r, out, a.browser or None, a.quality, not a.no_crops) for r in rows]
        t0 = time.time()
        with Pool(a.workers) as pool:
            for i, s in enumerate(pool.imap_unordered(capture, jobs), 1):
                c = s.get("counts") or {}
                print(f"[{i}/{len(jobs)}] {s['status']:15s} {s['url']}  {sum(c.values())} comp ({int(time.time() - t0)}s)", flush=True)
    n = export_jsonl(out)
    print("components.jsonl:", n, "dòng")
    return 0


if __name__ == "__main__":
    sys.exit(main())
