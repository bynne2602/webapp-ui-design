"""Kiểm link nguồn của skill/rules: in mã HTTP cuối cùng cho từng URL (theo redirect).

Chạy trên máy có internet: python check_links.py rule-sources.txt > link-report.tsv
"""
import sys
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) webapp-ui-design-linkcheck/1.0"


def check(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept-Language": "en,vi"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, r.geturl()
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 404, 400, 429, 501):
                continue
            return e.code, url
        except Exception as e:  # noqa: BLE001
            if method == "HEAD":
                continue
            return type(e).__name__, url
    return "?", url


def main():
    urls = [u.strip() for u in open(sys.argv[1], encoding="utf-8") if u.strip()]
    print("status\turl\tfinal_url")
    for u in urls:
        s, f = check(u)
        print(f"{s}\t{u}\t{f}", flush=True)


if __name__ == "__main__":
    main()
