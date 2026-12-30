## Examples

Good examples:

> `src/services/auth.py:L87` — `get_user()` returns `Optional[User]` but
> this call on L87 accesses `.email` without a None check. If the user was
> deleted between the token validation and this lookup, this will raise
> `AttributeError` in production. **Fix:** guard with `if user is None`.

> `src/api/routes/orders.py:L34-L41` — This loop issues one DB query per
> order item inside `create_order()`. With a large cart this becomes an N+1.
> **Fix:** batch-insert with `bulk_create()` or `add_all()`.

## Checks

### Python-specific

- **Type safety** — missing type hints on public function signatures,
  unsafe `Any` usage, `Optional` values accessed without None checks,
  `cast()` hiding real type mismatches
- **Exception handling** — bare `except:` or overly broad `except Exception`,
  swallowed exceptions without logging, missing `finally` for resource cleanup
- **Data model & validation** — Pydantic/dataclass fields missing validators
  or constraints, mutable default arguments, `__eq__` without `__hash__`
- **Async patterns** — mixing sync and async calls (blocking the event loop),
  missing `await`, unclosed async resources (clients, sessions, connections)
- **Database & ORM** — N+1 query patterns, missing indices for new query
  filters, raw SQL without parameterised queries, missing migrations for
  schema changes, transaction boundaries too broad or too narrow
- **Dependencies & imports** — circular imports, heavy imports at module level
  that slow startup, missing or unpinned dependencies
- **Security** — f-string or `.format()` in SQL/shell commands (injection),
  `pickle`/`eval`/`exec` on untrusted input, secrets in source or logs,
  `DEBUG=True` or verbose error responses leaking to production
- **Testing** — `assert` without a message in tests, mocking too broadly
  (hiding real bugs), tests that pass regardless of implementation
