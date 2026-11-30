from ui_intel.generate.design_system import generate, ramp
from ui_intel.validate.contrast import ratio


def test_ramp_has_steps():
    r = ramp("#0f766e")
    assert {50, 500, 900} <= set(r)


def test_generated_primary_passes_contrast():
    res = generate("#f59e0b", "minimal", "amber")  # vàng: khó đạt contrast với chữ trắng
    rep = res["report"] if "report" in res else res
    c = rep["contrast"]
    assert c["light on-primary"] >= 4.5 and c["dark on-primary"] >= 4.5
