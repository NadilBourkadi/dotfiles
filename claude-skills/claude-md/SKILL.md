---
name: claude-md
description: CLAUDE.md Generator — generate or update a CLAUDE.md for the current repo
argument-hint: [language]
context: fork
agent: general-purpose
background: false
---

# CLAUDE.md Generator

**Language:** use `$ARGUMENTS` if given; otherwise detect it from the repo (python, else generic). Read `${CLAUDE_SKILL_DIR}/languages/<language>.md` before starting (use `generic.md` if there is no file for that language). Its **Checks** section adds language-specific guidance below.

You are generating (or updating) a CLAUDE.md file for this project.

**Goal:** Produce a concise, opinionated CLAUDE.md that gives an AI agent
everything it needs to work effectively in this codebase — and nothing more.

---

## 1. Explore the project

Before writing anything, build a mental model of the codebase:

- **Tech stack** — languages, frameworks, key libraries
- **Architecture** — directory layout, core modules, data flow
- **Build & test** — how to build, run, test, lint, format
- **Git conventions** — branching model, commit style, CI checks
- **Dependency management** — package manager, lock files, monorepo tooling
- **Existing CLAUDE.md** — if one exists, read it carefully

Spend time here. A good CLAUDE.md comes from understanding the project,
not from a template.

---

## 2. Check for existing CLAUDE.md

- **If one exists:** propose targeted updates. Preserve project-specific
  content. Don't rewrite sections that are already good. Show a diff of
  what you'd change and why.
- **If none exists:** generate from scratch using the structure below.

---

## 3. Structure

A good CLAUDE.md covers these sections (skip any that don't apply):

### Project overview
One paragraph: what this project is, what it does, who it's for.

### Working style
```
**Be an active partner, not a passive executor.** Don't just do what
you're told — think critically about whether it's the right thing to do.

- Challenge instructions that contradict existing rules — cite the
  specific rule.
- Push back on bad ideas — explain why, suggest an alternative.
- Suggest improvements proactively.
- Flag contradictions and ambiguity — ask rather than guessing.
- Explain your reasoning when disagreeing.
- Accept overrides gracefully.
```

### Shell commands
```
Always run commands from the working directory using the simplest form
so that blanket permissions can be granted in Claude Code.

- Never use `-C` — the working directory is already correct.
- Never prefix with inline env vars — for non-interactive autosquash,
  use `git -c sequence.editor=true rebase --autosquash`.
- Prefer explicit file lists over `git add -A`.
```

### Code structure
```
- One concern per file — single, clear responsibility per module.
- Keep files under ~300 lines — split before extending.
- Split before extending — restructure as a preparatory commit before
  adding new content.
- Flat over nested — more files in a directory over deeply nested
  subdirectories.
- Name files by what they contain — avoid vague names like utils.py,
  helpers.py, or misc.py.
```

### Git conventions
```
- Atomic commits — one logical change per commit, codebase builds and
  passes tests at every commit. Aim for under 500 lines changed; break
  larger tasks into a sequence of smaller commits.
- Feature branches — never commit directly to main.
- Rebase before merge — clean, minimal series of atomic commits.
- Push and open a PR when work is complete — don't wait to be asked.
- No Co-Authored-By lines in commits.
```

### PR & Review workflow
```
Phase 1 — Build:
  Branch → atomic commits → squash → push + gh pr create

Phase 2 — Address review feedback:
  Read comments → fixup commits →
  git -c sequence.editor=true rebase --autosquash → force-push

Merge via:
  gh pr merge <number> --rebase --delete-branch

Key rules:
  --force-with-lease only (never bare --force)
  Resolve conflicts carefully (never drop commits)
  Confirm before force-pushing
```

### Warnings policy
```
- Zero warnings in tests — fix the root cause, don't suppress.
- Only suppress as a last resort, with a comment explaining why.
```

### Tech stack & architecture
Project-specific: languages, frameworks, directory layout, key files,
data flow.

### Development commands
Project-specific: build, test, lint, format, run, deploy commands.

### Key patterns
Project-specific: patterns, conventions, and idioms unique to this
codebase.

Then apply the **Checks** section of the language file.

---

## 4. Output format

### 4a. Exploration summary
Brief bullet list of what you found: tech stack, architecture, existing
conventions, notable patterns.

### 4b. Proposed CLAUDE.md
The full content, ready to write to the file. If updating an existing
file, show only the changes with context.

### 4c. Key decisions
Explain any non-obvious choices: why you included or excluded certain
sections, how you adapted generic guidelines to this project's specifics.

### 4d. Next steps
What the user should verify, customize, or add after the initial
generation.

---

## 5. Guardrails

- **Maximise signal per token** — CLAUDE.md is loaded into every
  conversation. Each line competes with actual work for context space.
  Eliminate filler, merge overlapping rules, prefer terse lists over prose,
  cut anything inferable from the codebase. 50 tight lines > 500 thorough ones.
- **Review for token efficiency** — after drafting, re-read and cut any line
  that doesn't carry actionable information. Compress verbose rules into
  single lines.
- **Be specific** — "run `poetry run pytest tests/ -v`" not "run the
  tests". Include actual commands, actual file paths, actual thresholds.
- **Be opinionated** — state conventions as rules, not suggestions. "Never
  commit to main" not "try to avoid committing to main".
- **Preserve existing content** — when updating, don't delete
  project-specific knowledge that's still accurate.
- **Skip generic fluff** — no "this document provides guidance for AI
  agents". The reader knows what a CLAUDE.md is.
- **Adapt the generic guidelines** — the blocks above are starting points.
  Adjust wording, add project-specific details, remove what doesn't apply.
  Don't copy-paste blindly.
- **Default: single-pass.** Most projects should be handled in one
  sequential pass.
