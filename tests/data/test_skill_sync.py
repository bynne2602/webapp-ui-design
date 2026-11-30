import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_adapters_in_sync():
    ns = runpy.run_path(str(ROOT / "tools" / "sync_skill.py"), run_name="__test__")
    assert ns["main"](["--check"]) == 0


def test_skill_md_under_150_lines():
    assert len((ROOT / "skill" / "SKILL.md").read_text(encoding="utf-8").splitlines()) <= 150


def test_all_workflows_exist():
    text = (ROOT / "skill" / "SKILL.md").read_text(encoding="utf-8")
    import re
    for wf in set(re.findall(r"workflows/([a-z-]+\.md)", text)):
        assert (ROOT / "skill" / "workflows" / wf).exists(), wf
    assert len(list((ROOT / "skill" / "workflows").glob("*.md"))) == 15


def test_skill_ids_exist(catalog):
    import re
    ids = {e.id for e in catalog}
    pat = re.compile(r"`((?:cmp|ptn|lay|sty|fnd|mot|int|ux|a11y|plt|ind|anti)\.[a-z0-9-]+)`")
    missing = set()
    for f in (ROOT / "skill").rglob("*.md"):
        for m in pat.findall(f.read_text(encoding="utf-8")):
            if m not in ids:
                missing.add((f.name, m))
    assert not missing, missing
