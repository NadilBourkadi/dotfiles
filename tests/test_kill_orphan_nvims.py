"""kill-orphan-nvims ends processes, so every command it asks is a stand-in.

The process ids are above any real pid_max, and `kill` is replaced by a
function that only records its arguments.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

PANE = 9000001
SHELL_IN_PANE = 9000002
NVIM_IN_PANE = 9000003
EMBED_IN_PANE = 9000004
ORPHAN = 9000010
ORPHAN_EMBED = 9000011
ORPHAN_2 = 9000012

# Each stub answers only the exact question the function should ask; any other
# selector or output field gets a failure and no output.
STUBS = {
    "tmux": """
case "$*" in
  info) [ -f "$FAKE/tmux-running" ] ;;
  'list-panes -a -F #{pane_pid}') cat "$FAKE/panes" ;;
  *) exit 1 ;;
esac
""",
    "pgrep": """
case "$*" in
  "-P $2") cat "$FAKE/children-$2" 2>/dev/null ;;
  '-x nvim') cat "$FAKE/nvims" 2>/dev/null ;;
  *) exit 1 ;;
esac
""",
    "ps": """
[ "$*" = "-p $2 -o args=" ] && cat "$FAKE/args-$2" 2>/dev/null
""",
}


@pytest.fixture
def world(tmp_path):
    fake = tmp_path / "fake"
    stubs = tmp_path / "stubs"
    fake.mkdir()
    stubs.mkdir()
    for name, body in STUBS.items():
        (stubs / name).write_text("#!/bin/sh\n" + body)
        (stubs / name).chmod(0o755)
    for name in ("cat", "grep"):
        (stubs / name).symlink_to(shutil.which(name))
    (fake / "tmux-running").touch()
    (fake / "panes").write_text(f"{PANE}\n")
    (fake / f"children-{PANE}").write_text(f"{SHELL_IN_PANE}\n")
    (fake / f"children-{SHELL_IN_PANE}").write_text(f"{NVIM_IN_PANE}\n")
    (fake / f"children-{NVIM_IN_PANE}").write_text(f"{EMBED_IN_PANE}\n")
    return tmp_path


def nvims(world, processes):
    fake = world / "fake"
    (fake / "nvims").write_text("".join(f"{pid}\n" for pid in processes))
    for pid, args in processes.items():
        (fake / f"args-{pid}").write_text(args + "\n")


def run(world, *args):
    """Return the finished process and the list of `kill` calls made."""
    log = world / "killed"
    script = """
compdef() { :; }
kill() { print -r -- "$*" >> "$KILL_LOG"; }
source "$1"
shift
kill-orphan-nvims "$@"
"""
    result = subprocess.run(
        [
            shutil.which("zsh"),
            "-f",
            "-c",
            script,
            "zsh",
            ROOT / "zsh" / "functions.zsh",
            *args,
        ],
        env={
            "HOME": str(world),
            "PATH": str(world / "stubs"),
            "FAKE": str(world / "fake"),
            "KILL_LOG": str(log),
        },
        cwd=world,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    return result, log.read_text().splitlines() if log.exists() else []


MIXED = {
    NVIM_IN_PANE: "nvim file",
    EMBED_IN_PANE: "nvim --embed",
    ORPHAN: "nvim notes",
    ORPHAN_EMBED: "nvim --embed",
    ORPHAN_2: "nvim",
}


def test_stops_without_tmux(world):
    nvims(world, MIXED)
    (world / "fake" / "tmux-running").unlink()
    result, killed = run(world)
    assert result.returncode == 1
    assert "tmux is not running" in result.stdout
    assert killed == []


def test_never_picks_an_nvim_below_a_tmux_pane(world):
    nvims(world, {NVIM_IN_PANE: "nvim", EMBED_IN_PANE: "nvim --embed"})
    result, killed = run(world)
    assert result.returncode == 0, result.stderr
    assert "No orphaned nvim processes found (2 active in tmux)" in result.stdout
    assert killed == []


def test_dry_run_ends_nothing(world):
    nvims(world, MIXED)
    result, killed = run(world, "--dry-run")
    assert result.returncode == 0, result.stderr
    assert "Found 3 orphaned" in result.stdout
    assert "dry run" in result.stdout
    assert killed == []


def test_term_for_ordinary_ones_and_kill_only_for_embed(world):
    nvims(world, MIXED)
    result, killed = run(world)
    assert result.returncode == 0, result.stderr
    assert killed == [f"{ORPHAN} {ORPHAN_2}", f"-9 {ORPHAN_EMBED}"]
    assert "(2 SIGTERM, 1 SIGKILL)" in result.stdout
