---
name: feature-audit
description: Feature Audit — inventory the project's current features and suggest prioritised, buildable next features
argument-hint: [language]
context: fork
agent: general-purpose
background: false
---

# Feature Audit

**Language:** use `$ARGUMENTS` if given; otherwise detect it from the repo (python, react-web, swift, else generic). Read `${CLAUDE_SKILL_DIR}/languages/<language>.md` before starting (use `generic.md` if there is no file for that language). Its **Examples** section shows the expected style and its **Checks** section adds language-specific guidance below.

You are auditing this project for feature gaps and improvement opportunities.

**Goal:** Understand what the project does, inventory its current features,
and produce prioritised, actionable suggestions for what to build next.
Suggestions must be practical and buildable — not wishlists. Sample
representative files to understand capabilities; do not attempt to read
every file.

---

## 1. Scope

Understand the full project by default. If I specify a particular area or
product surface, limit your audit to that scope.

---

## 2. Understand Current State

Work in three phases:

### Phase 1 — Project Identity
- Read entry points, README, config files, and manifests
- Determine what the project does, who it's for, and what problem it solves
- Identify the project's maturity level (prototype, MVP, established)

### Phase 2 — Feature Inventory
- Map the current feature set by reading key modules, routes, commands,
  or screens
- Note what the project already does well
- Identify features that exist but feel incomplete

### Phase 3 — Gap Analysis
- Compare the feature set against reasonable expectations for this type
  of project
- Identify missing table-stakes features, quality-of-life improvements,
  and growth opportunities
- Consider the user's workflow and where friction likely exists

---

## 3. Suggestion Standards

Every suggestion must be specific enough to act on. Include what to build,
why it matters, and what it builds on.

See the **Examples** section of the language file.

---

## 4. Feature Categories

Organise suggestions into these tiers:

- **`table-stakes`** — features users expect by default; missing these feels broken
- **`quality-of-life`** — reduces friction or saves time for regular users
- **`power-user`** — advanced features for heavy or technical users
- **`growth`** — features that expand the project's reach or capabilities

### General

- **Data persistence** — can users save, export, or resume their work?
- **Error recovery** — what happens when things go wrong? Can users recover?
- **Configuration** — can users customise behaviour without editing source?
- **Documentation** — is there enough for a new user to get started?
- **Feedback and status** — does the project communicate what it's doing?

Then apply the **Checks** section of the language file.

---

## 5. Output Format

### 5a. Project Summary

A brief overview (3–5 sentences) covering:
- What the project does
- Its current maturity and feature completeness
- The most impactful area for improvement

### 5b. Feature Suggestions

Present each suggestion as:

```
### <tier> — <short title>

<What to build and the user problem it solves or friction it removes.>

**Builds on:** <existing code or infrastructure it leverages>
**Effort:** small (< 1 hour) / medium (hours) / large (days)
```

### 5c. Priority Recommendation

Suggest an implementation order that:
- Addresses table-stakes gaps first
- Respects dependency ordering (feature B requires feature A)
- Front-loads high-impact, low-effort items
- Groups related features that share infrastructure work

---

## 6. Agent Team Guidance

- **Default: single-pass.** Most projects should be handled in one
  sequential pass.
- **Teams:** only consider splitting work if the project spans multiple
  distinct product areas (e.g. a CLI tool + a web dashboard).
- **Max agents:** 2. One per product area. The lead synthesises and
  de-duplicates suggestions.
- **Never** use agents just to organise your own thinking.

---

## 7. Guardrails

- **Practical and buildable only.** Every suggestion must be something that
  could realistically be built given the project's current state and stack.
  No pie-in-the-sky features.
- **Respect the project's scope.** Don't suggest features that would
  fundamentally change what the project is. A CLI tool doesn't need a web
  dashboard; a personal project doesn't need enterprise auth.
- **Cite evidence.** Ground each suggestion in something you observed — a
  missing pattern, an incomplete flow, a user friction point visible in the
  code.
- **Don't suggest what already exists.** Verify that a feature is actually
  missing before suggesting it.
- **Quality over quantity.** 5 excellent suggestions beat 20 vague ones.
  Aim for 8–15 total suggestions across all tiers.
