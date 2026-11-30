import json

from ui_intel.analyze.platform_detect import detect


def test_detect_next_tailwind(tmp_path):
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {"next": "15", "react": "19"}, "devDependencies": {"tailwindcss": "4"}}))
    r = detect(tmp_path)
    assert "nextjs" in r["frameworks"] and "web" in r["platforms"] and "tailwind" in r["styling"]


def test_detect_flutter(tmp_path):
    (tmp_path / "pubspec.yaml").write_text("name: app\n")
    r = detect(tmp_path)
    assert "flutter" in r["frameworks"] and {"ios", "android"} <= set(r["platforms"])


def test_detect_swiftui(tmp_path):
    (tmp_path / "App.swift").write_text("import SwiftUI\nstruct A: App {}\n")
    r = detect(tmp_path)
    assert "ios" in r["platforms"] or "macos" in r["platforms"]
