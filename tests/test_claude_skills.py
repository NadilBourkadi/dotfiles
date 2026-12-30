import os
import subprocess
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "claude-skills"


def test_install_links_every_skill_and_agent(tmp_path):
    subprocess.run(
        [SKILLS / "install.sh"],
        env={**os.environ, "HOME": str(tmp_path)},
        cwd=tmp_path,
        check=True,
    )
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
