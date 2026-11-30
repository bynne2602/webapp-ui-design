from ui_intel.validate.polish import evaluate, grade, hardcoded_colors


def base_metrics(**kw):
    m = {"fontSizes": {"16": 900, "14": 300, "24": 60, "40": 30}, "weights": {"400": 1, "600": 1},
         "families": {"inter": 50}, "spacings": [{"el": "p", "k": "margin", "v": 16}] * 20,
         "textColors": {"#111": 40, "#555": 10}, "bgColors": {"#fff": 5}, "radii": {"8px": 4}, "shadows": {},
         "iconSizes": {}, "contrastFails": [], "longLines": [], "tightLH": [], "tinyText": [], "lefts": [24, 24, 24],
         "heads": [{"lvl": 1, "size": 40}, {"lvl": 2, "size": 24}], "styles": "", "nEls": 100}
    m.update(kw)
    return m


def test_clean_page_scores_100():
    score, issues, _ = evaluate(base_metrics())
    assert score == 100 and not issues and grade(score) == "A"


def test_many_font_sizes_and_default_font_are_major():
    sizes = {str(s): 100 for s in (10, 11, 13, 15, 17, 19, 21, 23, 27, 33)}
    score, issues, _ = evaluate(base_metrics(fontSizes=sizes, families={"times new roman": 50}))
    rules = {i.rule: i.severity for i in issues}
    assert rules["type-scale"] == "major" and rules["default-font"] == "major"
    assert score <= 78


def test_contrast_fail_and_offgrid_spacing():
    sp = [{"el": "div", "k": "padding", "v": 13}] * 5 + [{"el": "div", "k": "padding", "v": 16}] * 5
    cf = [{"el": "span", "text": "x", "ratio": 3.1, "need": 4.5}]
    _, issues, stats = evaluate(base_metrics(spacings=sp, contrastFails=cf))
    rules = {i.rule for i in issues}
    assert {"spacing-grid", "text-contrast"} <= rules and stats["spacing_offgrid"] == 0.5


def test_heading_order_and_h1_count():
    _, issues, _ = evaluate(base_metrics(heads=[{"lvl": 2, "size": 40}, {"lvl": 3, "size": 48}]))
    rules = {i.rule for i in issues}
    assert "heading-h1" in rules and "heading-order" in rules


def test_hardcoded_colors_ignores_variable_definitions():
    css = ":root{--brand:#7c3aed} .a{color:#7c3aed} .b{background:#123456} .c{color:var(--brand)}"
    hits = hardcoded_colors(css)
    assert len(hits) == 2
