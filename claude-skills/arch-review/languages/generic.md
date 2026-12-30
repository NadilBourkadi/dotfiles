## Examples

Good examples:

> **high — Scripts assume global tool versions with no pinning**
> `scripts/` contains 12 bash scripts that invoke `python`, `node`, and `jq`
> without version checks or pinning. A different version on a collaborator's
> machine produces silent failures. There is no `.tool-versions`, `mise.toml`,
> or equivalent. **Suggestion:** add a version manager config or a bootstrap
> script that validates tool versions. **Effort:** small

> **medium — Config spread across four formats with no single source of truth**
> Settings are split across `.env`, `config.yaml`, `Makefile` variables, and
> hardcoded values in `scripts/setup.sh`. Changing a port number requires
> editing three files. **Suggestion:** choose one canonical config source and
> have others read from it or be generated. **Effort:** medium

## Checks

### Additional checks

- **Script organisation** — are scripts discoverable (documented, in a
  consistent location)? Do they have a common error-handling pattern? Are
  there scripts that duplicate logic?
- **Configuration layering** — is there a clear hierarchy of defaults,
  environment overrides, and local overrides? Are config formats consistent
  or mixed without rationale?
- **Reproducibility** — can a new machine set up the project from scratch
  with documented steps? Are there undocumented manual steps or implicit
  dependencies on the host environment?
- **Tool and dependency management** — are tool versions pinned? Are
  external dependencies (CLI tools, runtimes, system packages) declared?
- **Automation surface** — are common tasks (build, test, lint, deploy)
  runnable via a single command? Is there a Makefile, Taskfile, or
  equivalent entry point?
- **File and directory conventions** — is the layout self-explanatory? Are
  generated files clearly separated from source files? Is the naming
  scheme consistent?
- **Portability** — does the project assume a specific OS or shell? Are
  platform-specific parts isolated and documented?
