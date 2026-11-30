from ui_intel.cli import main


def test_install_skill_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["install-skill", "--dir", str(tmp_path)]) == 0
    dest = tmp_path / ".claude/skills/webapp-ui-design"
    assert (dest / "SKILL.md").exists()
    assert (dest / "rules/15-theming-dark-light.md").exists()
    assert (dest / "scripts/.uid-home").read_text().strip()
    assert (dest / "scripts/.uid-python").read_text().strip()


def test_install_skill_global(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    assert main(["init", "--global"]) == 0
    for rel in (".claude/skills/webapp-ui-design", ".agents/skills/webapp-ui-design"):
        assert (tmp_path / rel / "SKILL.md").exists()
