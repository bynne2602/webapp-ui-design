import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "daily"))
import daily_update as du  # noqa: E402


def test_brand_groups_country_domains():
    assert du.brand("google.com.vn") == "google"
    assert du.brand("bbc.co.uk") == "bbc"
    assert du.brand("shop.example.com") == "example"
    assert du.host_of("https://www.Stripe.com/pricing") == "stripe.com"


def test_filters():
    assert du.BLOCK.search("best-casino-online.com")
    assert du.BLOCK.search("Nhà cái uy tín")
    assert not du.BLOCK.search("javascript.info")
    assert du.INFRA.search("cdn-foo")
    assert du.INFRA.search("api.example")
    assert not du.INFRA.search("socialmedia")


def test_distinct_new_counts_one_viewport_per_page(tmp_path):
    rows = [
        {"site": "a", "page": "home", "viewport": "desktop", "type": "button", "label": "Mua"},
        {"site": "a", "page": "home", "viewport": "desktop", "type": "button", "label": "Xem"},
        {"site": "a", "page": "home", "viewport": "phone", "type": "button", "label": "Mua"},
        {"site": "a", "page": "home", "viewport": "phone", "type": "button", "label": "Skip to content"},
        {"site": "b", "page": "home", "viewport": "phone", "type": "navbar"},
    ]
    f = tmp_path / "c.jsonl"
    f.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    dist, samples = du.distinct_new(f)
    assert dist["button"] == 2 and samples["button"] == 3
    assert dist["navbar"] == 1
    assert len(du.TYPES) == 26


def test_types_match_library():
    sys.path.insert(0, str(ROOT / "tools"))
    import build_component_library as bcl
    assert du.TYPES == bcl.ORDER


def test_bump_updates_every_version_file(tmp_path, monkeypatch):
    for rel in ("package.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "pyproject.toml",
                "README.md", "README.vi.md", "CHANGELOG.md"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text((ROOT / rel).read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(du, "ROOT", tmp_path)
    old, new = du.bump("2026-12-01", "- thử")
    a, b, c = old.split(".")
    assert new == f"{a}.{b}.{int(c) + 1}"
    for rel in ("package.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "pyproject.toml", "README.md"):
        txt = (tmp_path / rel).read_text(encoding="utf-8")
        assert new in txt and f'"{old}"' not in txt
    assert f"[dataset hằng ngày {new}] — 2026-12-01" in (tmp_path / "CHANGELOG.md").read_text(encoding="utf-8")


def test_brand_keys_catch_brand_tlds():
    assert "microsoft" in du.brand_keys("m365.cloud.microsoft")
    assert du.brand_keys("microsoft.com") & du.brand_keys("m365.cloud.microsoft")
    assert "cloud" not in du.brand_keys("m365.cloud.microsoft")
    assert not (du.brand_keys("vnexpress.net") & du.brand_keys("tuoitre.vn"))


def test_error_is_written_to_last_run(tmp_path):
    rc = du.main(["--work", str(tmp_path), "--skip-capture", "--date", "2000-01-02"])
    st = json.loads((tmp_path / "last-run.json").read_text(encoding="utf-8"))
    assert rc == 2 and st["error"]
