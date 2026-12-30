import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "claude-skills"


def run_section(dotfiles_dir, home):
    """Run only the skills section of init.zsh, never the whole script."""
    text = (ROOT / "init.zsh").read_text()
    section = text.split("\n# Claude Code skills\n", 1)[1]
    section = section.split("\n# Git config\n", 1)[0]
    return subprocess.run(
        ["zsh", "-f", "-c", f"set -e\n{section}\necho after-section\n"],
        env={**os.environ, "DOTFILES_DIR": str(dotfiles_dir), "HOME": str(home)},
        cwd=home,
        capture_output=True,
        text=True,
        check=True,
    )


def test_section_links_every_skill_and_agent(tmp_path):
    run_section(ROOT, tmp_path)
    for kind, sources in (
        ("skills", [skill.parent for skill in SKILLS.glob("*/SKILL.md")]),
        ("agents", list(SKILLS.glob("agents/*.md"))),
    ):
        links = {
            link.name: link.readlink()
            for link in (tmp_path / ".claude" / kind).iterdir()
        }
        assert sources
        assert links == {source.name: source for source in sources}


def test_missing_installer_warns_and_goes_on(tmp_path):
    result = run_section(tmp_path, tmp_path)
    assert "Warning: claude-skills/install.sh missing" in result.stdout
    assert "after-section" in result.stdout


def test_failing_installer_warns_and_goes_on(tmp_path):
    installer = tmp_path / "claude-skills" / "install.sh"
    installer.parent.mkdir()
    installer.write_text("#!/bin/sh\nexit 1\n")
    installer.chmod(0o755)
    result = run_section(tmp_path, tmp_path)
    assert "Warning: claude-skills/install.sh failed" in result.stdout
    assert "after-section" in result.stdout
