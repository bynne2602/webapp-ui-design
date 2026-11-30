import pytest
from pathlib import Path

pw = pytest.importorskip("playwright.sync_api")
FIX = Path(__file__).parents[1] / "fixtures"


def _browser_ok():
    from ui_intel.validate.browser import launch
    try:
        p, b = launch()
        b.close(); p.stop()
        return True
    except Exception:
        return False


pytestmark = pytest.mark.skipif(not _browser_ok(), reason="chromium không khả dụng")


def test_critique_good_vs_bad(tmp_path):
    from ui_intel.review.critique import critique
    good = critique(str(FIX / "good-page.html"), tmp_path / "g", sizes=("phone",), themes=("light",))
    bad = critique(str(FIX / "bad-page.html"), tmp_path / "b", sizes=("phone",), themes=("light",))
    assert good["score"] > bad["score"]
    assert not bad["pass"] and bad["fixes"]
    assert (tmp_path / "g" / "critique.md").exists()
    assert any(Path(s).suffix == ".png" and Path(s).exists() for s in good["shots"])
    assert len(good["visual_rubric"]) == 8
