## Examples

Good examples:

> **high — Circular imports between service modules**
> `src/services/auth.py` imports from `src/services/users.py`, which in
> turn imports from `src/services/auth.py`. This circular dependency is
> currently masked by import-time side effects and breaks when import order
> changes. **Suggestion:** extract the shared types into a separate
> `src/models/` module that both services import from. **Effort:** medium

> **medium — Utility functions duplicated across packages**
> `src/api/utils.py` and `src/cli/helpers.py` both contain nearly identical
> implementations of `format_timestamp()`, `slugify()`, and `retry_request()`.
> Changes to one are not reflected in the other. **Suggestion:** consolidate
> into a shared `src/common/` package. **Effort:** small

## Checks

### Python-specific

- **Package and module organisation** — is the project structured as a proper
  Python package with `__init__.py` files? Are modules grouped by domain or
  by technical layer? Is the top-level layout clear?
- **Class hierarchy vs functions** — are classes used where they add value
  (encapsulating state, polymorphism) or are there stateless classes that
  should be plain functions? Conversely, are there bags of loosely related
  functions that would benefit from a class?
- **Dependency injection patterns** — are dependencies hardcoded or
  injectable? Can components be tested in isolation?
- **ORM and data layer structure** — are database models cleanly separated
  from business logic? Are queries centralised or scattered across the
  codebase? Is there a clear repository or data access pattern?
- **Async vs sync mixing** — is the project consistently async or sync?
  Are there blocking calls inside async contexts or unnecessary async
  wrappers around sync code?
- **Import structure and circular deps** — are there circular imports? Are
  imports organised (stdlib → third-party → local)? Are there heavy
  top-level imports that slow startup?
- **Config management** — is configuration loaded from a single source
  (env vars, config file) or scattered across modules? Are defaults
  clearly defined?
- **CLI entry point organisation** — if the project has a CLI, is the
  argument parsing cleanly separated from business logic? Are subcommands
  modular?
- **Test structure mirroring source** — does the test directory mirror the
  source layout? Can you find the tests for a given module quickly? Are
  test utilities and fixtures shared appropriately?
