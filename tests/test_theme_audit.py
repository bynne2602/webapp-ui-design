import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_every_preset_passes_contrast_in_every_theme():
    rows, fails, notes = _load("audit_themes").audit()
    assert rows, "không tìm thấy export nào"
    assert not fails, fails[:5]
    assert not notes, notes[:5]
