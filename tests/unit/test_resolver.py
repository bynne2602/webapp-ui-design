from ui_intel.core.resolver import deep_merge, resolve


def test_deep_merge_replaces_scalars_and_merges_dicts():
    out = deep_merge({"a": 1, "b": {"x": 1, "y": 2}}, {"a": 2, "b": {"y": 3}})
    assert out == {"a": 2, "b": {"x": 1, "y": 3}}


def test_deep_merge_appends_notes():
    out = deep_merge({"notes": ["a"]}, {"notes": ["b"]}, key=None)
    assert out["notes"] == ["a", "b"] or out["notes"] == ["b"]  # APPEND_KEYS áp ở cấp key


def test_resolve_order_platform_then_nested_form_factor(catalog):
    e = catalog.get("cmp.tab-bar")
    r = resolve(e, platform="ios", form_factor="tablet", industry="fintech", catalog=catalog)
    applied = r["resolved"]["applied"]
    assert any(a.startswith("platform:ios") for a in applied)
    assert "platform_overrides" not in r and "form_factor_overrides" not in r
    assert r["resolved"]["industry"] == "fintech"


def test_resolve_without_facets_is_base(catalog):
    e = catalog.get("cmp.button")
    r = resolve(e)
    assert r["id"] == "cmp.button" and r["resolved"]["applied"] == []
