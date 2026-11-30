"""Tiện ích Playwright dùng chung cho check responsive / a11y / target-size (tùy chọn)."""
from __future__ import annotations

import os


class BrowserUnavailable(RuntimeError):
    pass


def launch():
    try:
        from playwright.sync_api import sync_playwright  # type: ignore
    except ImportError as exc:
        raise BrowserUnavailable("cần `pip install playwright` (và `playwright install chromium`) để chạy kiểm tra trên trình duyệt") from exc
    pw = sync_playwright().start()
    exe = os.environ.get("UID_CHROMIUM") or (os.path.exists("/opt/pw-browsers/chromium") and "/opt/pw-browsers/chromium") or None
    kwargs = {"headless": True}
    if exe and os.path.isfile(exe):
        kwargs["executable_path"] = exe
    try:
        browser = pw.chromium.launch(**kwargs)
    except Exception as exc:
        pw.stop()
        raise BrowserUnavailable(f"không mở được Chromium: {exc}") from exc
    return pw, browser


def to_url(target: str) -> str:
    if target.startswith(("http://", "https://", "file://")):
        return target
    return "file://" + os.path.abspath(target)
