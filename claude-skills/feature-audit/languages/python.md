## Examples

Good examples:

> **table-stakes — Save and load functionality**
> The CLI game in `src/game.py` has no way to persist progress. Quitting
> loses all state. Adding `--save` and `--load` flags with JSON serialisation
> of the game state would make the project usable for longer sessions.
> **Builds on:** existing `GameState` dataclass in `src/models.py`.
> **Effort:** small

> **quality-of-life — Verbose and quiet output control**
> All commands produce the same level of output regardless of context.
> Adding `--verbose` (debug details) and `--quiet` (errors only) flags
> would make the tool usable in both interactive and scripted contexts.
> **Builds on:** existing `print()` calls could be routed through a
> logging-based output layer.
> **Effort:** medium

## Checks

### Python-specific

- **CLI features** — is the help text complete and accurate? Are there
  missing flags for common operations (`--output`, `--format`, `--dry-run`)?
  Is output formatting consistent? Is shell completion available?
- **Configuration and settings persistence** — can users save preferences
  or settings between runs? Is there a config file, or must everything be
  passed as flags?
- **Plugin and extension points** — could the project benefit from a plugin
  system or hook mechanism for user customisation?
- **Data persistence and save/load** — can users save progress, export
  results, or resume interrupted operations?
- **Logging and debug modes** — is there a way to get detailed output for
  debugging? Are log levels configurable?
- **Packaging and distribution** — is the project installable via pip? Could
  it benefit from a standalone binary (PyInstaller, Nuitka)? Is there a
  `pyproject.toml` or `setup.py`?
- **Scripting and automation hooks** — can the project be used
  programmatically from other Python code? Are there importable functions
  or just a CLI entry point?
- **Replay and undo functionality** — for stateful operations, can users
  undo the last action or replay a sequence of operations?
