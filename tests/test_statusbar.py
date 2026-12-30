"""The two Claude status bar scripts, run in a made-up home.

PATH holds only stand-ins and the few real tools the scripts use. `kill` is a
bash builtin, so BASH_ENV replaces it with a function that answers from a list.
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "bin" / "claude-statusbar-hook"
STATUS = ROOT / "bin" / "claude-statusbar-status"

LIVE_1 = 9000001
LIVE_2 = 9000002
LIVE_3 = 9000003
LIVE_4 = 9000004
LIVE_5 = 9000005
DEAD = 9000009


class Home:
    def __init__(self, root):
        self.root = root
        self.stubs = root / "stubs"
        self.state = root / ".claude" / "statusbar"
        self.sessions = root / ".claude" / "sessions"
        self.stubs.mkdir()
        self.sessions.mkdir(parents=True)
        for name in ("cat", "date", "grep", "jq", "mkdir", "mktemp", "mv", "rm", "tr"):
            (self.stubs / name).symlink_to(shutil.which(name))
        self.stub("tmux", 'echo "$*" >> "$HOME/tmux.log"')
        # `ps -o ppid= -p <pid>` answers from a file named after the pid.
        self.stub("ps", 'cat "$HOME/ppid-$4" 2>/dev/null')
        (root / "bash_env").write_text(
            'kill() { [ "$1" = -0 ] && grep -qxF "$2" "$HOME/live"; }\n'
        )
        self.live(LIVE_1, LIVE_2, LIVE_3)

    def stub(self, name, body):
        (self.stubs / name).write_text(f"#!/bin/sh\n{body}\n")
        (self.stubs / name).chmod(0o755)

    def live(self, *pids):
        (self.root / "live").write_text("".join(f"{pid}\n" for pid in pids))

    def session(self, pid):
        (self.sessions / f"{pid}.json").write_text(json.dumps({"pid": pid}))

    def state_file(self, sid, pid, state, pane=""):
        self.state.mkdir(exist_ok=True)
        path = self.state / f"{sid}.json"
        path.write_text(json.dumps({"pid": pid, "state": state, "tmux_pane": pane}))
        return path

    def tmux_calls(self):
        log = self.root / "tmux.log"
        return log.read_text().splitlines() if log.exists() else []

    def run(self, script, *args, stdin="", **env):
        return subprocess.run(
            [shutil.which("bash"), script, *args],
            input=stdin,
            env={
                "HOME": str(self.root),
                "PATH": str(self.stubs),
                "TMPDIR": str(self.root),
                "BASH_ENV": str(self.root / "bash_env"),
                **env,
            },
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )

    def hook(self, event, sid="abc", **env):
        payload = json.dumps({"session_id": sid, "cwd": "/work"})
        result = self.run(HOOK, event, stdin=payload, **env)
        assert result.returncode == 0, result.stderr
        return result


@pytest.fixture
def home(tmp_path):
    return Home(tmp_path)


@pytest.fixture
def claude(home):
    """A live Claude process two levels above the hook: hook <- shell <- claude.

    The hook's parent is this test process, which stands for the shell.
    """
    (home.root / f"ppid-{os.getpid()}").write_text(f"  {LIVE_1}\n")
    home.session(LIVE_1)
    return home


@pytest.mark.parametrize(
    "event, state",
    [
        ("SessionStart", "working"),
        ("UserPromptSubmit", "working"),
        ("PreToolUse", "working"),
        ("Notification", "waiting"),
        ("Stop", "waiting"),
    ],
)
def test_hook_writes_the_state_for_each_event(claude, event, state):
    claude.hook(event, TMUX_PANE="%7")
    written = json.loads((claude.state / "abc.json").read_text())
    assert written["state"] == state
    assert written["pid"] == LIVE_1
    assert written["session_id"] == "abc"
    assert written["cwd"] == "/work"
    assert written["tmux_pane"] == "%7"
    assert claude.tmux_calls() == [f"set-option -w -t %7 @claude_status {state}"]


@pytest.mark.parametrize("case", ["no session file", "session of a dead process"])
def test_hook_writes_nothing_for_an_unknown_process(home, case):
    # Both cases have a real chain to walk: the shell is alive, and has a parent.
    home.live(os.getpid(), LIVE_1, LIVE_2)
    parent = DEAD if case == "session of a dead process" else LIVE_1
    (home.root / f"ppid-{os.getpid()}").write_text(f"{parent}\n")
    if case == "session of a dead process":
        home.session(DEAD)
    old = home.state_file("abc", LIVE_2, "waiting")
    before = old.read_text()
    home.hook("PreToolUse")
    home.hook("Stop", sid="new")
    assert list(home.state.iterdir()) == [old]
    assert old.read_text() == before


def test_session_end_removes_the_file_even_for_an_unknown_process(home):
    home.state_file("abc", LIVE_2, "waiting")
    home.hook("SessionEnd")
    assert list(home.state.iterdir()) == []


@pytest.mark.parametrize("stdin", ["", "not json", "{}", "[1]"])
def test_hook_exits_0_on_bad_or_empty_input(claude, stdin):
    result = claude.run(HOOK, "Stop", stdin=stdin)
    assert result.returncode == 0, result.stderr
    assert not claude.state.exists()


def test_hook_exits_0_without_jq(claude):
    (claude.stubs / "jq").unlink()
    claude.hook("Stop")
    assert not claude.state.exists()


def status(home):
    result = home.run(STATUS)
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_status_counts_only_live_sessions_and_removes_stale_files(home):
    home.live(LIVE_1, LIVE_2, LIVE_3, LIVE_4, LIVE_5)
    for pid in (LIVE_1, LIVE_2, LIVE_3, LIVE_4, DEAD):
        home.session(pid)
    home.state_file("one", LIVE_1, "waiting")
    home.state_file("two", LIVE_2, "waiting")
    home.state_file("three", LIVE_3, "working")
    home.state_file("four", LIVE_4, "working")
    home.state_file("dead", DEAD, "waiting", pane="%3")
    # Running, but not a Claude session: a recycled pid.
    home.state_file("recycled", LIVE_5, "working")
    assert (
        status(home) == "#[fg=#f38ba8 bold]\uf085 2 waiting · 2 working #[fg=#6c7086]| "
    )
    assert sorted(path.name for path in home.state.iterdir()) == [
        "four.json",
        "one.json",
        "three.json",
        "two.json",
    ]
    assert home.tmux_calls() == ["set-option -uw -t %3 @claude_status"]


def test_status_shows_working_sessions(home):
    for pid in (LIVE_1, LIVE_2):
        home.session(pid)
    home.state_file("one", LIVE_1, "working")
    home.state_file("two", LIVE_2, "working")
    assert status(home) == "#[fg=#a6e3a1]\uf085 2 working #[fg=#6c7086]| "


def test_status_prints_nothing_without_sessions(home):
    assert status(home) == ""
    home.state.mkdir()
    assert status(home) == ""
    home.session(DEAD)
    home.state_file("dead", DEAD, "working")
    assert status(home) == ""
    assert list(home.state.iterdir()) == []
