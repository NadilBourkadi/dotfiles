## Examples

Good examples:

> **high — Error messages show raw stack traces instead of actionable guidance**
> When `scripts/build.sh` fails due to a missing dependency, the user sees a
> raw `command not found` error with no indication of what to install or how.
> **Suggestion:** catch known failure modes and print a clear message with
> a fix (e.g. "jq is required but not installed. Run: brew install jq").

> **medium — No visual distinction between info and warning output**
> All script output uses plain text to stdout. Warnings about skipped files
> blend in with normal progress messages and are easy to miss.
> **Suggestion:** prefix warnings with a distinct label or colour, and
> consider a summary of warnings at the end.

## Checks

### Additional checks

- **CLI output quality** — are messages clear, concise, and well-formatted?
  Is output structured for human readability (progress indicators, section
  headers, whitespace)?
- **Help and usage text** — do scripts and commands print helpful usage
  information when invoked incorrectly or with `--help`? Are flags and
  arguments documented?
- **Error messages** — do errors explain what went wrong and suggest a fix,
  or do they dump raw technical output? Are exit codes meaningful?
- **Verbosity control** — can users control output detail (quiet mode for
  CI, verbose mode for debugging)? Is the default verbosity level
  appropriate?
- **Colour and formatting** — is colour used purposefully (errors in red,
  success in green) and does it degrade gracefully when piped or in a
  non-colour terminal?
- **Progress feedback** — do long-running operations show progress? Can
  users tell if something is still working or has hung?
- **Destructive action safety** — are irreversible operations guarded with
  confirmation prompts or dry-run defaults? Is the user warned before
  data loss?
- **Configuration UX** — are defaults sensible? Is it easy to override
  settings without editing source files? Are config file locations
  documented and predictable (XDG, `~/.config/`)?
