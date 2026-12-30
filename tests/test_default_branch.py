import os
import subprocess
from pathlib import Path

import pytest

NVIM = Path(__file__).resolve().parents[1] / "nvim"


@pytest.mark.parametrize(
    "branches, origin_head, expected",
    [
        (["master", "main"], "trunk", "trunk"),
        (["master"], None, "master"),
        (["main"], None, "main"),
        (["other"], None, "main"),
    ],
)
def test_default_branch(tmp_path, branches, origin_head, expected):
    repo = tmp_path / "repo"
    repo.mkdir()
    home = tmp_path / "home"
    home.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "XDG_"))}
    env["HOME"] = str(home)

    def run(*args):
        return subprocess.run(
            args, cwd=repo, env=env, check=True, capture_output=True, text=True
        )

    run("git", "init", "-q", "-b", branches[0])
    run(
        "git",
        "-c",
        "user.name=t",
        "-c",
        "user.email=t@t",
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "x",
    )
    for branch in branches[1:]:
        run("git", "branch", branch)
    if origin_head:
        run(
            "git",
            "symbolic-ref",
            "refs/remotes/origin/HEAD",
            f"refs/remotes/origin/{origin_head}",
        )

    result = run(
        "nvim",
        "--headless",
        "--clean",
        "--cmd",
        f"set rtp^={NVIM}",
        "-c",
        "lua io.stdout:write(require('core.utils').default_branch())",
        "-c",
        "qa!",
    )
    assert result.stdout == expected
