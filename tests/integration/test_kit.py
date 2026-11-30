"""Kiểm hành vi kit.js trên trang gallery thật (bỏ qua nếu không có Chromium)."""
from pathlib import Path
import pytest

pytest.importorskip("playwright.sync_api")
from ui_intel.validate.browser import launch, BrowserUnavailable  # noqa: E402

PAGE = (Path(__file__).parents[2] / "examples" / "06-kit-gallery" / "index.html").as_uri()


@pytest.fixture(scope="module")
def page():
    try:
        pw, browser = launch()
    except BrowserUnavailable as e:
        pytest.skip(str(e))
    pg = browser.new_page(viewport={"width": 1280, "height": 800})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(PAGE)
    pg.evaluate("localStorage.clear(); sessionStorage.clear()")
    pg.reload()
    pg.errors = errors
    yield pg
    browser.close(); pw.stop()


def test_no_js_errors_and_closed_overlays_hidden(page):
    assert page.errors == []
    for sel in ["#lead", "#slide", "#confirm", "#sheet", "#drawer", "#lb"]:
        assert not page.is_visible(sel), sel


def test_dialog_open_close_returns_focus(page):
    page.click(".ui-btn--danger[data-ui-open=confirm]")
    assert page.is_visible("#confirm")
    assert page.evaluate("document.activeElement.textContent.trim()") == "Huỷ"  # nút an toàn được focus
    page.keyboard.press("Escape")
    assert not page.is_visible("#confirm")


def test_mega_menu_click_and_escape(page):
    btn = page.locator("[data-ui-mega]")
    btn.click()
    assert btn.get_attribute("aria-expanded") == "true" and page.is_visible("#mega-1")
    page.keyboard.press("Escape")
    assert btn.get_attribute("aria-expanded") == "false" and not page.is_visible("#mega-1")


def test_teaser_opens_lead_popup_multistep(page):
    page.click(".ui-teaser")
    assert page.is_visible("#lead")
    page.click("#lead [data-next-step]")
    assert page.is_visible("#lead form[data-lead]")
    page.keyboard.press("Escape")
    assert not page.is_visible("#lead")
    page.wait_for_function("localStorage.getItem('ui:popup:lead') !== null", timeout=2000)  # nhớ đã đóng


def test_menu_keyboard(page):
    page.click("[popovertarget=file-menu]")
    page.wait_for_function("document.activeElement && document.activeElement.getAttribute('role') === 'menuitem'", timeout=2000)
    assert page.evaluate("document.activeElement.getAttribute('role')") == "menuitem"
    page.keyboard.press("ArrowDown")
    assert "Tạo bản sao" in page.evaluate("document.activeElement.textContent")
    page.keyboard.press("Escape")


def test_cookie_choice_remembered(page):
    page.click("[data-consent=reject]")
    assert not page.is_visible("[data-ui-cookie]")
    assert page.evaluate("JSON.parse(localStorage.getItem('ui:cookie')).v") == "reject"


def test_lightbox_navigation(page):
    page.click("[data-ui-lightbox] button >> nth=1")
    assert page.is_visible("#lb")
    assert page.inner_text("#lb [data-count]") == "2 / 6"
    page.keyboard.press("ArrowRight")
    assert page.inner_text("#lb [data-count]") == "3 / 6"
    page.keyboard.press("Escape")
