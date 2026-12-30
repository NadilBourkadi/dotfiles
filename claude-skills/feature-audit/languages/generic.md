## Examples

Good examples:

> **table-stakes — No way to check installed tool versions**
> The project requires `jq`, `yq`, and `shellcheck` but there is no command
> to verify the environment is set up correctly. Users discover missing tools
> through cryptic errors mid-run.
> **Builds on:** existing `scripts/` directory.
> **Effort:** small

> **quality-of-life — Dry-run mode for destructive operations**
> `scripts/cleanup.sh` deletes old artifacts with no preview. Adding a
> `--dry-run` flag that prints what would be deleted before acting would
> prevent accidental data loss.
> **Builds on:** existing cleanup logic.
> **Effort:** small

## Checks

### Additional categories

- **Automation gaps** — are there manual steps that could be scripted?
  Repetitive workflows that could have a shortcut command?
- **Cross-platform support** — does it only work on one OS or shell? Would
  supporting an additional platform be straightforward?
- **Discoverability** — can a new user figure out what's available and how to
  use it? Is there a help command, a README, or inline documentation?
- **Composability** — can individual parts be used independently, or does
  everything require running a monolithic entry point?
- **Validation and safety** — do destructive or side-effecting operations
  have dry-run modes, confirmation prompts, or undo mechanisms?
- **Idempotency** — can setup and configuration scripts be run multiple times
  safely, or do they fail or duplicate state on re-run?
- **Update and migration path** — can users pull updates without manually
  resolving conflicts in their local customisations? Is there versioning
  or a changelog?
