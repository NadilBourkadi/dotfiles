## Examples

Good examples:

> `scripts/deploy.sh:L15` — This uses `cd deploy && rm -rf *` but if the `cd`
> fails (directory doesn't exist), `rm -rf *` runs in the repo root. **Fix:**
> use `cd deploy || exit 1`, or combine with `&&`.

> `config/settings.yaml:L42` — The `database_url` value is hardcoded to a
> staging host. This will be picked up in production unless overridden.
> **Fix:** use a placeholder or environment variable reference.

## Checks

### Additional checks

- **Shell scripts** — proper quoting (`"$var"` not `$var`), `set -euo pipefail`
  or equivalent error handling, POSIX portability where intended, safe use of
  `cd` before destructive commands
- **Configuration files** — valid syntax (YAML, TOML, JSON), no hardcoded
  secrets or environment-specific values, clear separation of defaults vs
  overrides
- **Build and CI pipelines** — dependency pinning (exact versions, not floating
  tags), caching correctness, idempotent steps, secrets not leaked in logs
- **File permissions and shebangs** — executable scripts have correct shebangs,
  sensitive files aren't world-readable
- **Cross-language boundaries** — serialisation format consistency (JSON field
  naming, date formats), interface contracts between scripts or services,
  encoding assumptions (UTF-8)
- **Path handling** — hardcoded absolute paths, missing handling of spaces in
  paths, platform-specific separators where portability matters
