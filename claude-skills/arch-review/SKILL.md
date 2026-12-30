---
name: arch-review
description: Architecture Review — architecture review of the codebase: structure, boundaries, coupling and design risks
argument-hint: [language]
model: opus
context: fork
agent: general-purpose
background: false
---

# Architecture Review

**Language:** use `$ARGUMENTS` if given; otherwise detect it from the repo (python, react-web, swift, else generic). Read `${CLAUDE_SKILL_DIR}/languages/<language>.md` before starting (use `generic.md` if there is no file for that language). Its **Examples** section shows the expected style and its **Checks** section adds language-specific guidance below.

You are reviewing the architecture and structural health of this project.

**Goal:** Produce actionable findings about structural issues, maintainability
risks, and coupling problems. Focus on how the codebase is organised rather
than line-level code quality. Sample representative files — do not attempt to
read every file.

---

## 1. Scope

Review the full project by default. If I specify a particular area or module,
limit your review to that scope.

---

## 2. Exploration Methodology

Work in three phases, sampling representative files at each stage:

### Phase 1 — Map Structure
- List top-level directories and key files (entry points, configs, manifests)
- Build a mental model of the module/package layout
- Identify the intended architecture pattern (if any)

### Phase 2 — Trace Key Flows
- Pick 2–3 important flows (e.g. a user action end-to-end, a data pipeline,
  an API request lifecycle)
- Trace each flow through the layers, noting where it crosses module boundaries
- Identify shared state, common utilities, and integration points

### Phase 3 — Assess Cross-Cutting Concerns
- Error handling strategy — is it consistent across modules?
- Configuration and environment handling
- Logging, observability, and debugging affordances
- Dependency management — external libs, internal shared code

---

## 3. Finding Standards

Rate every finding by impact and include enough context for someone unfamiliar
with the codebase to understand the issue.

See the **Examples** section of the language file.

---

## 4. What to Look For

Apply each category where relevant to the project.

### General

- **Module boundaries** — are responsibilities cleanly separated? Do modules
  have clear public interfaces or does everything reach into everything?
- **Duplication** — significant logic repeated across modules (not trivial
  one-liners, but actual duplicated behaviour)
- **Abstraction quality** — are abstractions earning their complexity? Are
  there leaky abstractions that force callers to know implementation details?
- **Dependency direction** — do higher-level modules depend on lower-level
  ones (good) or vice versa? Are there circular dependencies?
- **Naming consistency** — are files, modules, and key types named following
  a coherent convention?
- **Dead code** — modules, files, or significant code paths that are no
  longer reachable
- **State management** — is state ownership clear? Are there multiple sources
  of truth for the same data?
- **Configuration sprawl** — config split across too many files/formats, or
  magic values scattered through the codebase

Then apply the **Checks** section of the language file.

---

## 5. Output Format

### 5a. Architecture Summary

A concise overview of the project's structure (5–10 bullets):
- Architecture pattern in use (or lack thereof)
- Key modules and their responsibilities
- Data flow direction
- External dependencies and integration points
- Overall structural health assessment

### 5b. Findings by Impact

Group findings into three tiers:

- **`high`** — structural issue causing active pain or blocking progress
- **`medium`** — maintainability risk that will compound over time
- **`low`** — minor inconsistency or improvement opportunity

Each finding should include:
- **What:** clear description of the issue
- **Where:** specific files or directories involved
- **Why it matters:** the concrete consequence (not just "bad practice")
- **Effort estimate:** small (< 1 hour), medium (hours), large (days)

### 5c. Refactoring Roadmap

Organise actionable improvements into three phases:

1. **Quick wins** — low-effort fixes with immediate benefit
2. **Foundation** — structural changes that enable further cleanup
3. **Follow-up** — larger improvements that build on the foundation work

---

## 6. Agent Team Guidance

- **Default: single-pass.** Most projects should be handled in one
  sequential pass.
- **Teams:** only consider splitting work if the project has 50+ files with
  clear module boundaries that can be assessed independently.
- **Max agents:** 3. One per major module or layer. Each agent reviews its
  area and the lead synthesises findings.
- **Never** use agents just to organise your own thinking.

---

## 7. Guardrails

- **Sample, don't exhaust.** Read representative files from each area, not
  every file. Aim for breadth of understanding, not completeness.
- **Structure, not style.** Focus on architectural concerns, not formatting
  or code style issues. Do not comment on naming conventions for local
  variables, indentation, or bracket placement.
- **No implementation.** Describe what should change and why, but do not
  write the code. Keep suggestions at the architectural level.
- **Be proportional.** A small utility project does not need the same depth
  of review as a large application. Scale your analysis to the project's
  complexity.
- **Cite files.** Every finding must reference specific files or directories.
  Do not make abstract claims without evidence.
