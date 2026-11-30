from pathlib import Path

from ui_intel.validate.ux_rules import check_html

FIX = Path(__file__).resolve().parents[1] / "fixtures"


def ids(html):
    return {f.entity for f in check_html(html)}


def test_bad_page_triggers_rules():
    found = ids((FIX / "bad-page.html").read_text(encoding="utf-8"))
    for e in ["anti.placeholder-as-label", "anti.missing-alt-text", "anti.div-as-button",
              "anti.unlabeled-icon-button", "anti.disabled-zoom", "anti.removed-focus-outline",
              "anti.multiple-primary-cta", "anti.confirmshaming", "anti.unannounced-new-tab"]:
        assert e in found, e


def test_good_page_is_clean():
    found = check_html((FIX / "good-page.html").read_text(encoding="utf-8"))
    assert [f for f in found if f.severity in ("critical", "major")] == [], found
