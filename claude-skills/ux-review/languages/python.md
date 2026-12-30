## Examples

Good examples:

> **medium — Inconsistent error message formatting**
> Error messages in `src/commands/export.py` use red ANSI colour and a
> "Error:" prefix, while `src/commands/import.py` prints plain unformatted
> messages to stdout instead of stderr. Some errors include suggestions for
> fixing the problem; others just state what went wrong. **Suggestion:**
> route all errors through a shared `error()` output function that
> consistently formats with colour, writes to stderr, and includes
> actionable guidance.

> **high — Help text missing for subcommands**
> Running `mytool import --help` prints only "usage: mytool import [args]"
> with no description of what the command does, what arguments it accepts,
> or examples of usage. Compare with `mytool export --help` which has full
> documentation. **Suggestion:** add descriptions and usage examples to all
> subcommand parsers.

## Checks

### Python CLI-specific

- **Output formatting consistency** — is the use of colour, tables, and
  text alignment consistent across all commands? Are there commands that
  produce noticeably different formatting styles?
- **Error message quality** — are error messages actionable (telling users
  what to do), specific (pointing to the exact problem), and consistent
  (same format everywhere)? Are they written to stderr?
- **Help text completeness** — does `--help` provide clear descriptions,
  argument explanations, and usage examples for every command and
  subcommand?
- **Progress indicators** — do long-running operations show progress (bars,
  spinners, percentage)? Are there operations that appear to hang with no
  feedback?
- **Interactive prompts** — are confirmation prompts, selection menus, and
  input prompts consistent in style? Do dangerous operations require
  explicit confirmation? Can prompts be skipped with `--yes` or `--force`
  for scripting?
- **Command structure consistency** — do command names follow a consistent
  convention (verb-noun, noun-verb)? Are flag names consistent (`--output`
  vs `--out` vs `-o` across commands)?
- **Exit codes** — does the tool return appropriate exit codes (0 for
  success, non-zero for failure)? Are different failure types
  distinguishable by exit code?
- **Terminal compatibility** — does the tool detect terminal capabilities
  (colour support, width) and adapt? Does piped output omit colour codes
  and interactive elements?
