## Checks

### Additional considerations for multi-language projects

When the project uses multiple languages or is primarily configuration
and scripts:

- Note which language is primary vs supporting (e.g. "Python backend with
  Bash deploy scripts")
- Document the build/run command for each language separately
- Call out cross-language boundaries: serialisation formats, API contracts,
  shared configuration
- For script-heavy projects, document the expected shell (bash, zsh, POSIX sh)
  and any required tools (jq, curl, make)
