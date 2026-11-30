#!/usr/bin/env python3
"""Bổ sung dataset component mỗi ngày từ site thật mới, rồi ra bản và đẩy lên GitHub/PyPI/npm.

Chạy trên máy nghiên cứu (Windows, Task Scheduler gọi run_daily.ps1). Cloud không chạy được vì proxy chặn site.

    python pipeline/daily/daily_update.py --work D:/webapp-ui-design/dataset-capture/daily \
        --base D:/webapp-ui-design/dataset-capture/v6/comp-out --push --publish

Mỗi lần chạy:
  1. git pull. Lấy danh sách domain thật từ Tranco top 1M (tải lại sau 30 ngày), bỏ domain/thương hiệu đã có
     trong pipeline/sites/*.csv, pipeline/sites/daily/*.csv hoặc đã thử ở các ngày trước.
  2. Lọc nhanh bằng HTTP: phải là trang HTML thật có điều hướng; loại hạ tầng (CDN, API), người lớn, cờ bạc.
  3. Chụp theo lô bằng component_capture.py (tôn trọng robots.txt) tới khi MỌI loại có ≥ --target mẫu khác nhau mới,
     hoặc hết giờ/hết số site cho phép. Thiếu thì ghi rõ trong báo cáo, không độn mẫu.
  4. Gộp với dữ liệu cũ, dựng lại docs/dataset/components + luật 18, ghi pipeline/sites/daily/<ngày>.csv
     và docs/dataset/daily/<ngày>.md.
  5. Tăng patch version, ghi CHANGELOG, chạy kiểm (validate --strict, pytest, sync-skill --check).
     Kiểm lỗi thì KHÔNG đẩy. Đạt thì commit + tag + push; --publish thì đăng PyPI (twine) và npm nếu máy đã cấu hình.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
COLLECT = ROOT / "pipeline" / "collect"
sys.path.insert(0, str(COLLECT))

TYPES = ["button", "navbar", "hero", "form", "input", "pricing", "card", "feature_grid", "footer", "announcement", "tabs",
         "accordion", "badge", "testimonial", "stats", "cookie", "modal", "cta_band", "table", "carousel", "sidebar",
         "bottom_bar", "search", "breadcrumb", "pagination", "logo_strip"]
TRANCO = "https://tranco-list.eu/top-1m.csv.zip"
UA = "webapp-ui-design-dataset/1.0 (UI research; respects robots.txt)"
SLD = {"com", "co", "net", "org", "gov", "edu", "ac", "or", "ne", "go", "info", "biz", "health", "int"}
BLOCK = re.compile(
    r"porn|xxx|sex|nsfw|adult|escort|hentai|nude|naked|onlyfans|xvideo|xnxx|xhamster|redtube|youporn|tube8|camgirl|"
    r"chaturbate|stripchat|livejasmin|fetish|milf|erotic|casino|gambl|poker|betting|sportsbook|slot|lottery|lotto|"
    r"1xbet|bet365|cá cược|ca-cuoc|nhà cái|nha-cai|tài xỉu|tai-xiu|lô đề|lo-de|nổ hũ|no-hu|đánh bài|danh-bai|"
    r"phim sex|\bjav\b|crack|warez|torrent|loan-shark", re.I)
INFRA = re.compile(r"(^|[.-])(cdn|api|static|img|images|assets|edge|dns|ns\d?|mail|smtp|mx|ads?|adserver|track|tracking|"
                   r"analytics|metrics|telemetry|pixel|tag|tags|cloudfront|akamai|fastly|azureedge|googleapis|gstatic|"
                   r"doubleclick|amazonaws|windowsupdate|update|push|sync|auth|login|sso|ocsp|crl|pki|ntp|stun|turn|"
                   r"storage|blob|s3|media|video|stream|content|files?|download|dl)\d*([.-]|$)", re.I)
INDUSTRY = [  # (ngành trong taxonomy, từ khoá trên title/description) — đoán thô, ghi kèm cột industry_guess
    ("fintech", r"bank|ngân hàng|finance|tài chính|payment|thanh toán|wallet|ví điện tử|invest|đầu tư|crypto|trading|chứng khoán|credit"),
    ("insurance", r"insurance|bảo hiểm"),
    ("ecommerce-fashion", r"fashion|thời trang|clothing|apparel|shoes|giày"),
    ("ecommerce-general", r"shop|store|mua sắm|buy online|marketplace|cửa hàng|siêu thị"),
    ("travel", r"travel|du lịch|hotel|khách sạn|flight|vé máy bay|booking|resort|tour"),
    ("food-beverage", r"restaurant|nhà hàng|food|đồ ăn|recipe|công thức|coffee|cà phê|delivery|giao đồ"),
    ("education", r"university|đại học|school|trường|course|khóa học|learn|học|education|giáo dục"),
    ("healthcare", r"health|sức khỏe|hospital|bệnh viện|clinic|phòng khám|medical|y tế|pharma|nhà thuốc"),
    ("government", r"\.gov|government|chính phủ|bộ |ministry|cổng thông tin"),
    ("media", r"news|tin tức|báo|magazine|tạp chí|journal|press"),
    ("entertainment", r"movie|phim|music|âm nhạc|tv|streaming|anime|truyện|comic"),
    ("gaming", r"game|trò chơi|esports"),
    ("automotive", r"car|ô tô|auto|xe máy|motor|vehicle"),
    ("real-estate", r"real estate|bất động sản|property|nhà đất|apartment|căn hộ"),
    ("developer-tools", r"developer|api|sdk|open source|github|devops|cloud|hosting"),
    ("saas", r"software|platform|saas|crm|analytics|automation|workflow|nền tảng|phần mềm"),
    ("telecom-utility", r"telecom|viễn thông|mobile network|internet|điện lực|electricity|water"),
    ("recruitment-hr", r"jobs?|việc làm|tuyển dụng|career|recruit"),
    ("nonprofit", r"charity|foundation|quỹ|nonprofit|donate"),
    ("sports-outdoor", r"sport|thể thao|football|bóng đá|outdoor"),
    ("beauty", r"beauty|làm đẹp|cosmetic|mỹ phẩm|skincare"),
]


def log(*a):
    print(dt.datetime.now().strftime("%H:%M:%S"), *a, flush=True)


def sh(cmd, cwd=ROOT, check=True, env=None):
    log("$", " ".join(map(str, cmd)))
    r = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, env=env, encoding="utf-8", errors="replace")
    if r.stdout.strip():
        print(r.stdout[-4000:], flush=True)
    if r.returncode and r.stderr.strip():
        print(r.stderr[-4000:], flush=True)
    if check and r.returncode:
        raise RuntimeError(f"lệnh lỗi ({r.returncode}): {' '.join(map(str, cmd))}")
    return r


def host_of(u: str) -> str:
    u = u.strip()
    if "://" not in u:
        u = "https://" + u
    return urlparse(u).netloc.lower().split(":")[0].removeprefix("www.")


def brand(h: str) -> str:
    """Nhãn thương hiệu: google.com.vn → google, bbc.co.uk → bbc. Dùng để không lấy amazon.de khi đã có amazon.com."""
    p = h.split(".")
    if len(p) >= 3 and len(p[-1]) == 2 and p[-2] in SLD:
        return p[-3]
    return p[-2] if len(p) >= 2 else h


GENERIC = {"www", "m", "en", "vn", "app", "apps", "web", "site", "home", "my", "cloud", "online", "shop", "store", "blog", "news",
           "mail", "portal", "global", "official", "login", "account", "com", "net", "org", "co", "gov", "edu"}


def brand_keys(h: str) -> set[str]:
    """Mọi nhãn có thể là thương hiệu: m365.cloud.microsoft → {cloud→bỏ, microsoft, m365}. Tránh lấy microsoft.com khi đã có."""
    keys = {brand(h)}
    keys |= {x for x in h.split(".") if len(x) >= 4 and x not in GENERIC}
    return keys - GENERIC



def known_sites():
    hosts, brands = set(), set()
    for f in list((ROOT / "pipeline" / "sites").glob("*.csv")) + list((ROOT / "pipeline" / "sites" / "daily").glob("*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            u = (r.get("url") or "").strip()
            if u.startswith("http"):
                h = host_of(u)
                hosts.add(h)
                brands |= brand_keys(h)
    return hosts, brands


def tranco(work: Path):
    f = work / "tranco-top-1m.csv"
    if not f.exists() or time.time() - f.stat().st_mtime > 30 * 86400:
        log("tải Tranco top 1M…")
        req = urllib.request.Request(TRANCO, headers={"User-Agent": UA})
        data = urllib.request.urlopen(req, timeout=120).read()
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            f.write_bytes(z.read(z.namelist()[0]))
    out = []
    for line in f.read_text(encoding="utf-8").splitlines():
        rank, _, dom = line.partition(",")
        if dom:
            out.append((int(rank), dom.strip().lower()))
    return out


def probe(item):
    """Lọc nhanh: trang chủ HTML thật, có điều hướng, không thuộc nhóm bị loại. Trả dict hoặc (None, lý do)."""
    rank, dom = item
    if BLOCK.search(dom) or INFRA.search(dom.rsplit(".", 1)[0]):
        return None, "domain bị loại"
    url = f"https://{dom}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html", "Accept-Language": "vi,en;q=0.8"})
        with urllib.request.urlopen(req, timeout=12) as r:
            if r.status >= 400 or "html" not in (r.headers.get("Content-Type") or ""):
                return None, "không phải HTML"
            final = r.geturl()
            body = r.read(400_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return None, type(e).__name__
    low = body.lower()
    title = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
    title = re.sub(r"\s+", " ", title.group(1)).strip()[:120] if title else ""
    desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', body, re.I)
    desc = desc.group(1)[:200] if desc else ""
    text = f"{dom} {title} {desc}"
    if BLOCK.search(text) or 'rating" content="adult' in low or "rta-5042-1996-1400-1577-rta" in low:
        return None, "nội dung bị loại"
    if len(body) < 3000 or low.count("<a ") < 8 or not re.search(r"<(nav|header)\b|role=[\"']navigation", low):
        return None, "không giống site có giao diện"
    if re.search(r"just a moment|attention required|access denied|captcha|domain (is )?for sale|parked", title, re.I):
        return None, "trang chặn/đỗ domain"
    lang = re.search(r"<html[^>]+lang=[\"']([a-zA-Z-]+)", body)
    lang = (lang.group(1).lower() if lang else "")
    fh = host_of(final)
    locale = "vi" if lang.startswith("vi") or fh.endswith(".vn") else ("en" if lang.startswith("en") or not lang else lang.split("-")[0])
    ind = next((k for k, rx in INDUSTRY if re.search(rx, text, re.I)), "unclassified")
    return {"url": f"https://{fh}" if fh else url, "industry": ind, "locale": locale, "note": f"tranco#{rank}",
            "title": title, "host": fh}, "ok"


def distinct_new(jsonl: Path):
    """Mẫu khác nhau theo cách của build_component_library: mỗi (site, trang, loại) lấy khung có nhiều mẫu nhất."""
    per = defaultdict(Counter)
    samples = Counter()
    if jsonl.exists():
        for line in open(jsonl, encoding="utf-8"):
            if not line.strip():
                continue
            c = json.loads(line)
            if c["type"] == "button" and re.search(r"skip|bỏ qua", c.get("label", ""), re.I):
                continue
            per[(c["site"], c["page"], c["type"])][c["viewport"]] += 1
            samples[c["type"]] += 1
    dist = Counter()
    for (_, _, t), v in per.items():
        dist[t] += max(v.values())
    return dist, samples


def capture_batch(rows, day_dir: Path, workers: int):
    import component_capture as cc
    f = day_dir / "batch.csv"
    with open(f, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["industry", "url", "locale", "note"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ("industry", "url", "locale", "note")})
    cc.main([str(f), "--out", str(day_dir / "comp-out"), "--workers", str(workers)])


def merge(base: Path | None, daily_root: Path, merged: Path):
    merged.mkdir(parents=True, exist_ok=True)
    for name in ("components.jsonl", "sites-components.jsonl"):
        srcs = ([base / name] if base and (base / name).exists() else []) + sorted(daily_root.glob(f"20*/comp-out/{name}"))
        with open(merged / name, "w", encoding="utf-8") as out:
            for s in srcs:
                with open(s, encoding="utf-8") as fh:
                    shutil.copyfileobj(fh, out)
    return merged / "components.jsonl", merged / "sites-components.jsonl"


def bump(day: str, line: str):
    pj = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    old = pj["version"]
    a, b, c = (int(x) for x in old.split("."))
    new = f"{a}.{b}.{c + 1}"
    for rel in ("package.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        p = ROOT / rel
        p.write_text(re.sub(r'("version":\s*")' + re.escape(old) + '"', r"\g<1>" + new + '"', p.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    p = ROOT / "pyproject.toml"
    p.write_text(re.sub(r'(?m)^version = "' + re.escape(old) + '"', f'version = "{new}"', p.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    for rel in ("README.md", "README.vi.md"):
        p = ROOT / rel
        p.write_text(p.read_text(encoding="utf-8").replace(f"skill-{old}-informational", f"skill-{new}-informational")
                     .replace(f"Skill {old}]", f"Skill {new}]"), encoding="utf-8", newline="\n")
    p = ROOT / "CHANGELOG.md"
    txt = p.read_text(encoding="utf-8")
    entry = f"## [dataset hằng ngày {new}] — {day}\n{line}\n\n"
    i = txt.find("\n## ")
    p.write_text(txt[:i + 1] + entry + txt[i + 1:] if i >= 0 else txt + "\n" + entry, encoding="utf-8", newline="\n")
    return old, new


def publish(new: str):
    res = {}
    if os.environ.get("TWINE_PASSWORD") or (Path.home() / ".pypirc").exists():
        try:
            sh([sys.executable, "tools/build_pypi.py"])
            files = [str(x) for x in (ROOT / "dist-pypi").iterdir()]
            sh([sys.executable, "-m", "twine", "upload", "--non-interactive", *files])
            res["pypi"] = f"đã đăng {new}"
        except Exception as e:  # noqa: BLE001
            res["pypi"] = f"lỗi: {e}"
    else:
        res["pypi"] = "bỏ qua: máy chưa có token PyPI (TWINE_PASSWORD hoặc ~/.pypirc)"
    npm = shutil.which("npm")
    if npm and sh([npm, "whoami"], check=False).returncode == 0:
        r = sh([npm, "publish", "--access", "public"], check=False)
        res["npm"] = f"đã đăng {new}" if r.returncode == 0 else "lỗi npm publish (xem log; token cần loại Automation/bypass 2FA)"
    else:
        res["npm"] = "bỏ qua: máy chưa đăng nhập npm (token trong ~/.npmrc)"
    return res


def main(argv=None):
    try:
        return run(argv)
    except Exception as e:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        a = _args(argv)
        f = Path(a.work) / "last-run.json"
        st_ = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"date": a.date}
        st_.update({"ok": False, "error": f"{type(e).__name__}: {e}"[:500], "finished": dt.datetime.now().isoformat(timespec="seconds")})
        f.write_text(json.dumps(st_, ensure_ascii=False, indent=1), encoding="utf-8")
        return 5


def _args(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, help="thư mục làm việc ngoài repo (ảnh cắt, jsonl thô)")
    ap.add_argument("--base", default="", help="comp-out của lần chụp lớn trước (v6) để gộp")
    ap.add_argument("--target", type=int, default=20, help="số mẫu khác nhau mới tối thiểu cho mỗi loại")
    ap.add_argument("--batch", type=int, default=40)
    ap.add_argument("--max-sites", type=int, default=700)
    ap.add_argument("--hours", type=float, default=5)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--top", type=int, default=300_000, help="chỉ lấy trong top N của Tranco")
    ap.add_argument("--vn-share", type=float, default=0.25, help="tỷ lệ site .vn/tiếng Việt mong muốn mỗi lô")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--publish", action="store_true")
    ap.add_argument("--skip-capture", action="store_true", help="chỉ gộp, dựng và ra bản (thử)")
    return ap.parse_args(argv)


def run(argv=None):
    a = _args(argv)
    t0 = time.time()
    work = Path(a.work)
    day_dir = work / a.date
    day_dir.mkdir(parents=True, exist_ok=True)
    status = {"date": a.date, "started": dt.datetime.now().isoformat(timespec="seconds"), "ok": False}
    (work / "last-run.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")

    if a.push:
        # phần dở dang của lần chạy lỗi trước: cất vào stash (không xoá) rồi về đúng origin/main
        if sh(["git", "status", "--porcelain"], check=False).stdout.strip():
            sh(["git", "stash", "push", "-u", "-m", f"daily: phần dở dang trước {a.date}"])
        sh(["git", "checkout", "main"])
        sh(["git", "pull", "--ff-only", "origin", "main"])
    hosts, brands = known_sites()
    tried_f = work / "tried.txt"
    tried = set(tried_f.read_text(encoding="utf-8").split()) if tried_f.exists() else set()
    picked_f = day_dir / "picked.jsonl"
    picked = [json.loads(x) for x in picked_f.read_text(encoding="utf-8").splitlines() if x.strip()] if picked_f.exists() else []
    for r in picked:
        hosts.add(r["host"])
        brands |= brand_keys(r["host"])

    if not a.skip_capture:
        cand = [(r, d) for r, d in tranco(work) if r <= a.top and d not in tried and d.removeprefix("www.") not in hosts
                and not (brand_keys(d) & brands)]
        random.Random(a.date).shuffle(cand)  # trộn theo ngày: không chỉ lấy site toàn cầu lớn nhất
        vn = [x for x in cand if x[1].endswith(".vn")]
        other = [x for x in cand if not x[1].endswith(".vn")]
        log(f"ứng viên: {len(cand)} ({len(vn)} .vn)")
        while True:
            dist, _ = distinct_new(day_dir / "comp-out" / "components.jsonl")
            below = {t: dist[t] for t in TYPES if dist[t] < a.target}
            log(f"loại chưa đủ {a.target} (đang có):", below or "không")
            if not below or len(picked) >= a.max_sites or time.time() - t0 > a.hours * 3600 or not (vn or other):
                break
            want = min(a.batch, a.max_sites - len(picked))
            n_vn = int(want * a.vn_share)
            batch = []
            while len(batch) < want and (vn or other):  # dò tiếp tới khi đủ lô, vì nhiều domain không qua bước lọc
                need_vn = sum(1 for r in batch if r["locale"] == "vi") < n_vn
                k = 2 * (want - len(batch))
                chunk = (vn[:k] if need_vn else []) + other[:k]
                if need_vn:
                    vn = vn[k:]
                other = other[k:]
                if not chunk:
                    chunk, vn = vn[:k], vn[k:]
                with ThreadPoolExecutor(16) as ex:
                    results = list(ex.map(probe, chunk))
                for (rank, dom), (rec, why) in zip(chunk, results):
                    tried.add(dom)
                    if not rec or len(batch) >= want or rec["host"] in hosts or brand_keys(rec["host"]) & brands:
                        continue
                    hosts.add(rec["host"])
                    brands |= brand_keys(rec["host"])
                    batch.append(rec)
            tried_f.write_text("\n".join(sorted(tried)), encoding="utf-8")
            if not batch:
                continue
            log(f"lô {len(batch)} site (đã chọn {len(picked)})")
            with open(picked_f, "a", encoding="utf-8") as fh:
                for r in batch:
                    fh.write(json.dumps(r, ensure_ascii=False) + "\n")
            picked += batch
            capture_batch(batch, day_dir, a.workers)

    dist, samples = distinct_new(day_dir / "comp-out" / "components.jsonl")
    sites_ok, sites_status = [], Counter()
    sj = day_dir / "comp-out" / "sites-components.jsonl"
    if sj.exists():
        for line in open(sj, encoding="utf-8"):
            s = json.loads(line)
            sites_status[s["status"]] += 1
            if s["status"] == "ok":
                sites_ok.append(s)
    short = {t: dist[t] for t in TYPES if dist[t] < a.target}  # loại chưa đủ → số mẫu khác nhau mới đang có
    status.update({"sites_tried": len(picked), "sites_ok": len(sites_ok), "status": dict(sites_status),
                   "distinct_new": {t: dist[t] for t in TYPES}, "samples_new": {t: samples[t] for t in TYPES},
                   "below_target_have": short})

    if not sites_ok:
        status["error"] = "không có site mới nào chụp được"
        (work / "last-run.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
        log(status["error"])
        return 2

    # ghi danh sách site + báo cáo vào repo
    info = {r["url"]: r for r in picked}
    dd = ROOT / "pipeline" / "sites" / "daily"
    dd.mkdir(parents=True, exist_ok=True)
    with open(dd / f"{a.date}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["industry", "url", "locale", "note", "status"], lineterminator="\n")
        w.writeheader()
        stat = {}
        if sj.exists():
            stat = {json.loads(x)["url"]: json.loads(x)["status"] for x in open(sj, encoding="utf-8") if x.strip()}
        for r in picked:
            w.writerow({"industry": r["industry"], "url": r["url"], "locale": r["locale"], "note": r["note"], "status": stat.get(r["url"], "chưa chụp")})
    comps_m, sites_m = merge(Path(a.base) if a.base else None, work, work / "merged")
    sh([sys.executable, "tools/build_component_library.py", str(comps_m), "--sites", str(sites_m)])
    summ = json.loads((ROOT / "docs" / "dataset" / "components" / "summary.json").read_text(encoding="utf-8"))
    rep = ROOT / "docs" / "dataset" / "daily"
    rep.mkdir(parents=True, exist_ok=True)
    vn_ok = sum(1 for s in sites_ok if s.get("locale") == "vi")
    L = [f"# Dataset component bổ sung ngày {a.date}", "",
         f"- Site mới thử: {len(picked)} (nguồn: Tranco top 1M, bỏ site/thương hiệu đã có). Chụp được: {len(sites_ok)} ({vn_ok} site Việt Nam). "
         f"Trạng thái: " + ", ".join(f"{k} {v}" for k, v in sites_status.most_common()) + ".",
         f"- Mục tiêu: ≥ {a.target} mẫu khác nhau mới cho mỗi loại. "
         + (f"**Đạt cả {len(TYPES)} loại.**" if not short else f"**{len(short)} loại chưa đủ** (không độn mẫu): " + ", ".join(f"{t} {n}" for t, n in short.items()) + "."),
         f"- Danh sách site: `pipeline/sites/daily/{a.date}.csv`. Ảnh cắt chỉ lưu trên máy nghiên cứu.", "",
         "| Loại | Mẫu khác nhau mới | Mẫu mới | Tổng khác nhau sau khi gộp |", "|---|---:|---:|---:|"]
    for t in TYPES:
        L.append(f"| {t} | {dist[t]} | {samples[t]} | {summ.get(t, {}).get('distinct', 0)} |")
    (rep / f"{a.date}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    status["report"] = f"docs/dataset/daily/{a.date}.md"

    line = (f"- {len(sites_ok)} site mới ({vn_ok} VN), {sum(samples.values())} mẫu mới, {sum(dist.values())} mẫu khác nhau mới. "
            + ("Đủ ≥ %d mẫu khác nhau mới cho cả 26 loại." % a.target if not short else
               "Chưa đủ %d ở: " % a.target + ", ".join(f"{t} {n}" for t, n in short.items()) + ".")
            + f" Báo cáo: `docs/dataset/daily/{a.date}.md`.")
    old, new = bump(a.date, line)
    status["version"] = new
    UID = [sys.executable, "-m", "ui_intel"]
    sh(UID + ["sync-skill"])
    checks = [UID + ["validate", "--strict"], [sys.executable, "-m", "pytest", "-q"], UID + ["sync-skill", "--check"]]
    for c in checks:
        r = sh(c, check=False)
        if r.returncode:
            status["error"] = f"kiểm lỗi: {' '.join(c)} — không đẩy"
            (work / "last-run.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
            log(status["error"])
            return 3
    if a.push:
        sh(["git", "add", "-A"])
        sh(["git", "commit", "-m", f"Dataset hằng ngày {a.date}: {len(sites_ok)} site mới, phiên bản {new}\n\n{line[2:]}"])
        sh(["git", "tag", f"v{new}"])
        for i in range(4):
            if sh(["git", "push", "origin", "main", "--tags"], check=False).returncode == 0:
                status["pushed"] = True
                break
            time.sleep(2 ** (i + 2))
        else:
            status["error"] = "git push lỗi 4 lần"
    if a.publish and status.get("pushed"):
        status["publish"] = publish(new)
    status["ok"] = not status.get("error")
    status["finished"] = dt.datetime.now().isoformat(timespec="seconds")
    (work / "last-run.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
    log("xong:", json.dumps({k: status.get(k) for k in ("version", "sites_ok", "below_target_have", "pushed", "publish", "error")}, ensure_ascii=False))
    return 0 if status["ok"] else 4


if __name__ == "__main__":
    sys.exit(main())
