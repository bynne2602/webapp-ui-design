import json

from ui_intel import cli


def run(capsys, *argv):
    code = cli.main(list(argv))
    out = capsys.readouterr().out
    return code, out


def test_search_bottom_nav_ios(built, capsys):
    code, out = run(capsys, "search", "bottom nav", "--platform", "ios", "--json")
    assert code in (0, None)
    hits = json.loads(out)
    assert hits[0]["id"] == "cmp.tab-bar"


def test_search_vietnamese(built, capsys):
    _, out = run(capsys, "search", "thanh tab dưới cho app ngân hàng", "--json")
    top = [h["id"] for h in json.loads(out)[:3]]
    assert "cmp.tab-bar" in top


def test_show_resolved(built, capsys):
    _, out = run(capsys, "show", "cmp.tab-bar", "--platform", "ios", "--form-factor", "tablet", "--json")
    d = json.loads(out)
    d = d[0] if isinstance(d, list) else d
    assert d["resolved"]["platform"] == "ios"


def test_related_and_refs(built, capsys):
    _, out = run(capsys, "related", "cmp.tab-bar", "--json")
    assert "plt.ios-hig" in out
    _, out = run(capsys, "refs", "cmp.tab-bar", "--json")
    assert "ref-" in out


def test_check_ux_exit_code(built, capsys, tmp_path):
    from pathlib import Path
    bad = Path(__file__).resolve().parents[1] / "fixtures" / "bad-page.html"
    code, out = run(capsys, "check", "ux", str(bad))
    assert code == 1 and "anti.placeholder-as-label" in out


def test_brief(built, capsys):
    _, out = run(capsys, "brief", "--purpose", "dashboard bán hàng", "--platform", "web", "--industry", "ecommerce", "--json")
    b = json.loads(out)
    assert b["entities"] if "entities" in b else b


def test_stats_and_version(built, capsys):
    assert run(capsys, "version")[0] in (0, None)
    assert run(capsys, "stats")[0] in (0, None)
