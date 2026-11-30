import pytest

from ui_intel.build import tokens_export as te


def test_resolve_aliases(paths):
    flat = te.resolved(paths, "light")
    v = flat["color.action.primary"]["value"]
    assert isinstance(v, str) and v.startswith("#")
    assert not any(isinstance(t["value"], str) and t["value"].startswith("{") for t in flat.values())


def test_dark_differs(paths):
    assert te.resolved(paths, "light")["color.bg.default"]["value"] != te.resolved(paths, "dark")["color.bg.default"]["value"]


@pytest.mark.parametrize("target", ["css", "tailwind", "swiftui", "compose", "flutter", "figma", "json"])
def test_export_targets(paths, tmp_path, target):
    files = te.export(paths, [target], tmp_path)
    assert files and all(f.exists() and f.stat().st_size > 100 for f in files)


def test_css_has_reduced_motion_and_dark(paths, tmp_path):
    css = te.export(paths, ["css"], tmp_path)[0].read_text(encoding="utf-8")
    assert "prefers-reduced-motion" in css and "prefers-color-scheme: dark" in css
    assert "--color-action-primary" in css


def test_presets_listed(paths):
    assert {"minimal", "glass", "brutalist", "fintech-trust"} <= set(te.list_presets(paths))
