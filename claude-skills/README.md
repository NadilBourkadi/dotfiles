# Claude Skills

Claude Code skills for reviewing and documenting codebases. Each skill is a
plain directory with a `SKILL.md` and optional per-language guidance.

## Install

```bash
./install.sh             # link skills and agents into ~/.claude/{skills,agents}
./install.sh --project   # link into the current repo's .claude/
./install.sh uninstall   # remove the links
```

The skills and agents are symlinked, so edits take effect immediately.
Re-run `./install.sh` only after adding, removing or renaming one, and
restart Claude Code after the first install so it picks up the agents.

## Skills

| Skill | What it does | Runs as |
|---|---|---|
| `/pr-review [language] [branch] [--fix]` | Read-only, line-anchored review of a branch (default: checked out) against its own PR's base, by two parallel sonnet reviewers: behaviour (does it work?) and design (is it the right, complete change?). For stacked PRs it also reads the rest of the stack for context. If the PR is open, it reads the existing PR comments and skips or reframes findings already raised or contrary to a reviewer's request. The coordination and merge run on your conversation's model. With `--fix`, on your own branch, it then fixes the findings and amends, and never pushes | your conversation, plus 2 agents |
| `/self-review [language]` | Alias for `/pr-review --fix` | your conversation |
| `/arch-review [language]` | Structure, boundaries, coupling and design risks | forked sub-agent, opus |
| `/ux-review [language]` | User-facing flows, states and accessibility | forked sub-agent |
| `/feature-audit [language]` | Inventory features and suggest what to build next | forked sub-agent |
| `/claude-md [language]` | Generate or update a CLAUDE.md for the repo | forked sub-agent |

Languages: `python`, `react-web`, `swift`, `generic` (`claude-md` has
`python` and `generic`). Leave the argument out to detect it from the repo;
an unknown language falls back to `generic`.

## Layout

```
<skill>/
├── SKILL.md              # frontmatter + instructions
└── languages/
    └── <language>.md     # ## Examples / ## Checks for one stack
agents/
└── <name>.md             # sub-agent definition (model, tools, instructions)
```

See `CLAUDE.md` for how to edit or add a skill.
