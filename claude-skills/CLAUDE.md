# Claude Skills

Claude Code skills, one directory per skill. Each skill is a plain
`SKILL.md` plus optional per-language guidance files. There is no build
step: `install.sh` symlinks the skill directories into Claude Code, so
edits are live immediately.

## Maintaining this file

When you make any structural change to this project (new conventions, new
task types, changed file layout, updated build behaviour), update this
CLAUDE.md to reflect it. Keep the document concise — replace outdated
information rather than appending, and remove anything no longer accurate.

## Working style

**Be an active partner, not a passive executor.** Don't just do what
you're told — think critically about whether it's the right thing to do.

- **Challenge instructions that contradict existing rules** — if asked to
  do something that conflicts with this document, say so immediately and
  cite the specific rule.
- **Push back on bad ideas** — if an approach seems wrong, fragile, or
  over-engineered, say why and suggest an alternative.
- **Suggest improvements proactively** — if you spot a better way to
  structure something, a missing edge case, or a simpler approach, raise it.
- **Flag contradictions and ambiguity** — if a request is vague or could be
  interpreted multiple ways, ask rather than guessing. If two instructions
  conflict, point out the conflict.
- **Explain your reasoning when disagreeing** — don't just say "no" —
  explain the trade-off so the decision can be made informed.
- **Accept overrides gracefully** — after raising a concern, if the decision
  is to proceed anyway, do so without relitigating.

## Shell commands

**Always run commands from the working directory using the simplest form**
so that blanket permissions can be granted in Claude Code.

- **Never use `-C`** — run `git status`, `git log`, etc. directly, not
  `git -C /path status`. The working directory is already correct.
- **Never prefix with inline env vars** — e.g.
  `GIT_SEQUENCE_EDITOR=true git rebase ...`. For non-interactive
  autosquash, use `git -c sequence.editor=true rebase --autosquash`.
- **Prefer explicit file lists** — `git add file1 file2` over `git add -A`.

## Git and PR workflow

All changes follow this workflow — no exceptions.

**In this repo, push and open the PR without waiting to be told.** Once the
self-review loop (step 4) is done, do it, then present the PR (step 6). This
holds on every machine, and it overrides any user-level instruction to hold
for approval before the first push (some machines have one, such as a
"Pushing: approval gate" in `~/.claude/CLAUDE.md`; others don't). Other
GitHub actions are not covered: never post PR comments, mark the PR ready,
tag reviewers, merge or close without an explicit instruction in that turn.

1. **Branch.** Create a descriptive feature branch (e.g.
   `fix/table-rendering`, `feat/new-language-go`). Never commit directly
   to `main`.
2. **Commit as you go.** After each meaningful, self-contained change,
   create an atomic commit. An atomic commit is one logical change —
   the codebase should build and pass tests at every commit. Don't
   batch unrelated changes together, and don't wait until the end to
   commit everything at once.
3. **Rebase.** Once the work is complete, rebase the feature branch to
   produce a clean, minimal series of atomic commits — small and focused,
   but not so numerous as to bloat the log. Squash fixups, reorder for
   logical flow, and write clear final messages. Do this proactively —
   present the user with a clean branch, don't ask permission first.
4. **Self-review loop.** After rebasing, run `/pr-review --fix`
   (optionally with the language; `/self-review` is an alias). It reviews,
   fixes the worthwhile findings and amends. If its report says `Highest
   severity this pass: high` or `blocker` (fixed or not), run it again to
   re-review the fix, and repeat until a pass reports lower. If a fourth pass still reports a `high`, stop and ask
   the user instead of looping. Don't stop for approval otherwise — go
   straight to step 5.
5. **Push and open a PR.** Push the branch and create a pull request on
   GitHub using `gh pr create`. Include a short summary and a test plan.
   Do this automatically — do not ask for permission to push or create
   the PR.
6. **Hand off for review.** Share the PR URL with the user and ask them
   to review. Do not merge yet.
7. **Action feedback or merge.**
   - If the user leaves comments on the PR, read them with
     `gh pr view <number> --comments` (or `gh api` for review comments),
     address them with new commits on the branch, push, and let the user
     know.
   - If the user approves, merge the PR on GitHub with
     `gh pr merge <number> --rebase --delete-branch`, then pull `main`
     locally.

Additional rules:

- Do not add a `Co-Authored-By` line to commit messages.
- **Keep commits small** — aim for under 500 lines changed. If a task
  is larger, break it into a sequence of smaller commits (e.g. refactor
  first, then add the feature). Smaller commits are easier to review,
  revert, and bisect.
- **Clean history before pushing.** Squash trial-and-error into logical
  commits. The final history should read as if each change was done
  correctly the first time.
- **`--force-with-lease` only** — never use bare `--force` after rebase.
- **Resolve conflicts carefully** — if rebase conflicts arise, resolve
  them; never drop commits.
- **Confirm before force-pushing** — always ask the user before running
  `git push --force-with-lease`.

## Code structure

- **One concern per file** — each module should have a single, clear
  responsibility.
- **Keep files under ~300 lines** — when a file approaches this size,
  proactively split it before adding more code.
- **Split before extending** — when a task will significantly grow a file,
  restructure as a preparatory commit before adding new content.
- **Flat over nested** — prefer more files in a directory over deeply
  nested subdirectories.
- **Name files by what they contain** — avoid vague names like `utils.py`,
  `helpers.py`, or `misc.py`.

## Structure

```
claude-skills/
├── install.sh                 # Symlinks <skill>/ and agents/*.md into ~/.claude/
├── agents/                    # Sub-agent definitions (model, tools, instructions)
│   └── pr-review-{behaviour,design}.md
└── <skill>/                   # e.g. pr-review/
    ├── SKILL.md               # Frontmatter + the skill's instructions
    ├── languages/
    │   └── <language>.md      # ## Examples / ## Checks for one stack
    └── common.md              # (pr-review) rules shared by both reviewer agents
```

Skills: `pr-review` (the most used), `self-review` (an alias for
`pr-review --fix`), `arch-review`, `ux-review`,
`feature-audit`, `claude-md`.

## How a skill is put together

- **Frontmatter** sets `name`, `description`, `argument-hint`, and how the
  skill runs. Review-style skills such as `arch-review` use
  `context: fork`, `agent: general-purpose` and `background: false` so they
  run as an isolated sub-agent and return their result. `model:` pins a
  model (`arch-review` uses `opus`). `pr-review` has no pin of its own: its
  coordination runs on the caller's model, and the sonnet pin lives in its
  agents (see Agents below).
- **Language guidance** lives in `languages/<language>.md`. The skill body
  tells the model to use `$ARGUMENTS` as the language or detect it from
  the repo, read `${CLAUDE_SKILL_DIR}/languages/<language>.md`, and fall
  back to `generic.md`. Each file has an optional `## Examples` section
  and a `## Checks` section that the body refers to by name.
- **Agents.** `pr-review` is not forked: its `SKILL.md` coordinates in the
  caller's conversation (arguments, base, ownership, intent, merge) and
  launches `pr-review-behaviour` and `pr-review-design` in parallel with
  two Agent calls. With `--fix` it then fixes the findings on the user's own
  branch (section 7 of its `SKILL.md`); the ownership gate for that lives in
  `pr-review`, next to where ownership is computed. The agents (`agents/*.md`) pin `model: sonnet` and
  `tools: Read, Grep, Glob, Bash`, and take the skill directory in their
  prompt to read `common.md` and `languages/<language>.md`. Bash can still
  write, so read-only is a rule in their prompts, not enforced by tools.
  New agent types are only seen after restarting Claude Code.
- **Shared text** is copied into each skill rather than included. Keep
  shared wording consistent by hand (e.g. the single-pass guardrail in
  `arch-review`, `ux-review`, `feature-audit` and `claude-md`; `pr-review`
  keeps its equivalents in `common.md`).

## Editing and testing

- Edit `SKILL.md` or a language file directly. The change is live in new
  Claude Code invocations — no rebuild.
- Test by invoking the skill (e.g. `/pr-review` on a branch) and checking
  it picks the right language file. `/pr-review --fix` on the branch is also
  step 4 of the workflow above.
- Run `./install.sh` again only after adding, removing or renaming a skill
  or agent, and restart Claude Code the first time agents are installed
  (`./install.sh uninstall` removes the links).

## Adding a skill or language

- **New skill:** create `<skill>/SKILL.md` (copy an existing one for the
  frontmatter shape), add `languages/generic.md` if it uses language
  guidance, add it to the skills table in `README.md`, then run
  `./install.sh`.
- **New language:** add `<skill>/languages/<language>.md` to each skill
  that should support it, and add the language to the detection list in
  that skill's `SKILL.md` and the languages line in `README.md`.
