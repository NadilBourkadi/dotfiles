"""The Windows Alacritty sync, run against a made-up Windows side.

The script tests for WSL through fixed paths and runs cmd.exe from /mnt/c, so
the tests run a copy with only those three paths replaced.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "bin" / "alacritty-windows-sync"


class Wsl:
    def __init__(self, root):
        self.home = root / "home"
        self.repo = root / "repo"
        self.stubs = root / "stubs"
        self.log = root / "interop.log"
        self.osrelease = root / "osrelease"
        appdata = root / "appdata"
        self.dest = appdata / "alacritty" / "alacritty.toml"
        mnt_c = root / "mnt-c"
        for folder in (
            self.home,
            self.repo / "bin",
            self.repo / "alacritty",
            self.stubs,
            appdata,
            mnt_c,
        ):
            folder.mkdir(parents=True)

        text = SCRIPT.read_text()
        for fixed, made_up in (
            ("/proc/sys/kernel/osrelease", self.osrelease),
            ("/run/WSL", root / "run-WSL"),
            ("/mnt/c", mnt_c),
        ):
            assert fixed in text
            text = text.replace(fixed, str(made_up))
        self.script = self.repo / "bin" / SCRIPT.name
        self.script.write_text(text)

        self.osrelease.write_text("5.15.0-Microsoft-standard-WSL2\n")
        self.theme = self.repo / "alacritty" / "theme.toml"
        self.windows = self.repo / "alacritty" / "windows.toml"
        self.theme.write_text("[colors.primary]\nbackground = '#1e1e2e'\n")
        self.windows.write_text(
            '[terminal.shell]\nargs = ["--distribution", "@DISTRO@"]\n'
        )

        for name in (
            "cat",
            "cmp",
            "cp",
            "dirname",
            "grep",
            "head",
            "mkdir",
            "mktemp",
            "mv",
            "rm",
            "tr",
        ):
            (self.stubs / name).symlink_to(shutil.which(name))
        # Each stand-in answers only the exact question the real tool would.
        win = "C:\\Users\\made-up\\AppData\\Roaming"
        self.stub(
            "cmd.exe",
            f"echo cmd.exe >> '{self.log}'\n"
            '[ "$#" = 2 ] && [ "$1" = /c ] && [ "$2" = \'echo %APPDATA%\' ] || exit 1\n'
            f"printf '%s\\r\\n' '{win}'",
        )
        self.stub(
            "wslpath",
            f'[ "$#" = 2 ] && [ "$1" = -u ] && [ "$2" = \'{win}\' ] || exit 1\n'
            f"echo '{appdata}'",
        )

    def stub(self, name, body):
        (self.stubs / name).write_text(f"#!/bin/sh\n{body}\n")
        (self.stubs / name).chmod(0o755)

    def run(self, *args):
        return subprocess.run(
            [shutil.which("bash"), self.script, *args],
            env={
                "HOME": str(self.home),
                "PATH": str(self.stubs),
                "TMPDIR": str(self.home),
                "WSL_DISTRO_NAME": "Made-Up",
            },
            cwd=self.home,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )

    def publish(self):
        result = self.run()
        assert result.returncode == 0, result.stderr
        return self.dest.read_text()


@pytest.fixture
def wsl(tmp_path):
    return Wsl(tmp_path)


def test_does_nothing_outside_wsl(wsl):
    wsl.osrelease.write_text("6.8.0-generic\n")
    result = wsl.run("--force")
    assert result.returncode == 0, result.stderr
    assert "not running under WSL" in result.stdout
    assert not wsl.log.exists()
    assert not wsl.dest.parent.exists()
    assert list(wsl.home.iterdir()) == []


def test_writes_the_generated_config(wsl):
    written = wsl.publish()
    assert written.startswith("# GENERATED FILE")
    assert "background = '#1e1e2e'" in written
    assert 'args = ["--distribution", "Made-Up"]' in written


def test_an_unchanged_result_writes_nothing(wsl):
    wsl.publish()
    before = wsl.dest.stat()
    wsl.log.unlink()
    result = wsl.run()
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    after = wsl.dest.stat()
    assert (after.st_ino, after.st_mtime_ns) == (before.st_ino, before.st_mtime_ns)
    assert not wsl.log.exists()


@pytest.mark.parametrize("which", ["theme", "windows"])
@pytest.mark.parametrize("args", [(), ("--force",)])
def test_a_missing_input_never_empties_the_target(wsl, which, args):
    written = wsl.publish()
    getattr(wsl, which).unlink()
    result = wsl.run(*args)
    assert result.returncode == 0, result.stderr
    assert f"missing {getattr(wsl, which)}" in result.stdout
    assert wsl.dest.read_text() == written


def test_an_empty_windows_input_is_not_published(wsl):
    written = wsl.publish()
    wsl.windows.write_text("")
    result = wsl.run("--force")
    assert result.returncode == 0, result.stderr
    assert "refusing to publish" in result.stdout
    assert wsl.dest.read_text() == written


@pytest.mark.parametrize("args", [("--bogus",), ("--force", "extra")])
def test_bad_arguments_exit_2(wsl, args):
    result = wsl.run(*args)
    assert result.returncode == 2
    assert "unknown argument" in result.stderr
    assert not wsl.dest.parent.exists()
