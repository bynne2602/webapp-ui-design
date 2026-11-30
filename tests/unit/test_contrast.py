import pytest

from ui_intel.validate.contrast import check_tokens, ratio


def test_ratio_black_white():
    assert ratio("#000000", "#ffffff") == pytest.approx(21.0, rel=1e-3)


def test_ratio_same_color():
    assert ratio("#777777", "#777777") == pytest.approx(1.0)


def test_ratio_alpha_composited():
    assert ratio("#00000080", "#ffffff") < ratio("#000000", "#ffffff")


@pytest.mark.parametrize("preset", [None, "minimal", "glass", "brutalist", "fintech-trust"])
def test_all_presets_pass(paths, preset):
    _, issues = check_tokens(paths, preset)
    assert [i for i in issues if i.level == "error"] == []
