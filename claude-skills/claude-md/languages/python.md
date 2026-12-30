## Checks

### Python-specific guidelines

When the project uses Python, include these additional sections in the
generated CLAUDE.md:

**Imports & types**
```
- Imports at the top of files — never inline imports within functions.
- Type hints on all public function signatures and class attributes.
- Use `Optional[X]` (or `X | None`) explicitly — never leave return
  types ambiguous.
```

**Dependency management**
```
- Poetry for dependency management (not pip).
- `poetry add <package>` to add, `poetry update <package>` to update.
- Always commit poetry.lock alongside pyproject.toml changes.
- Use version constraints: `poetry add package@^1.2` not unbounded.
```

**Data models**
```
- Pydantic for data classes that need validation or serialisation.
- Dataclasses for simple internal data structures without validation.
- Never use raw dicts for structured data that crosses function
  boundaries.
```

**Testing**
```
- pytest as the test framework.
- Zero warnings policy — fix root causes, suppress only as a last
  resort with a comment explaining why.
- Document any warning suppressions in pyproject.toml under
  [tool.pytest.ini_options].filterwarnings.
```

**Development commands** — detect and document:
- `poetry run pytest tests/ -v` (or the project's actual test command)
- `poetry run mypy .` (if mypy is configured)
- `poetry run ruff check .` (if ruff/flake8 is configured)
- `poetry run black --check .` (if black is configured)
