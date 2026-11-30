from ui_intel.core.taxonomy import fold


def test_fold_vietnamese():
    assert fold("Thanh điều hướng DƯỚI") == "thanh dieu huong duoi"
    assert fold("Đặt hàng") == "dat hang"


def test_normalize_facet_alias(taxonomy):
    assert taxonomy.normalize_facet("styles", "glass") == "glassmorphism"
    assert taxonomy.normalize_facet("platforms", "ios") == "ios"


def test_expand_query_synonyms(taxonomy):
    terms, ids = taxonomy.expand_query("bottom nav")
    assert "cmp.tab-bar" in ids or any("tab" in t for t in terms)
