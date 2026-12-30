"""bin/test itself, run from a copy with a stand-in pytest."""

import os
import shutil
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "bin" / "test"


def test_cdpath_cannot_select_another_checkout(tmp_path):
    repo, other, stubs = tmp_path / "repo", tmp_path / "other", tmp_path / "stubs"
    for folder in (repo / "bin", other / "bin", stubs):
        folder.mkdir(parents=True)
    shutil.copy(SCRIPT, repo / "bin" / "test")
    (stubs / "pytest").write_text("#!/bin/sh\npwd -P\n")
    (stubs / "pytest").chmod(0o755)

    result = subprocess.run(
        [shutil.which("bash"), "bin/test"],
        env={
            "PATH": f"{stubs}{os.pathsep}{os.defpath}",
            "CDPATH": str(other),
        },
        cwd=repo,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == f"{repo.resolve()}\n"
