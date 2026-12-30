---
name: ux-review
description: UX Review — UX review of the app's user-facing flows, states and accessibility
argument-hint: [language]
context: fork
agent: general-purpose
background: false
---

# UX Review

**Language:** use `$ARGUMENTS` if given; otherwise detect it from the repo (python, react-web, swift, else generic). Read `${CLAUDE_SKILL_DIR}/languages/<language>.md` before starting (use `generic.md` if there is no file for that language). Its **Examples** section shows the expected style and its **Checks** section adds language-specific guidance below.

You are reviewing the UI/UX quality and consistency of this project.

**Goal:** Identify inconsistencies, usability friction, and polish
opportunities in the user-facing surface. Focus on what the user sees and
experiences, not internal code architecture. Sample representative screens
and flows — do not attempt to read every file.

---

## 1. Scope

Review the full UI surface by default. If I specify particular screens or
flows, limit your review to that scope.

---

## 2. Exploration Methodology

Work in three phases:

### Phase 1 — Map UI Surface
- Identify all user-facing screens, views, pages, or commands
- Note the navigation structure and how users move between areas
- Catalog the major UI components and patterns in use

### Phase 2 — Walk Key Flows
- Trace 2–3 important user flows end-to-end (e.g. onboarding, core action,
  error recovery)
- Note friction points: extra clicks, confusing states, missing feedback
- Check transitions between steps for continuity

### Phase 3 — Audit Consistency
- Compare similar elements across different screens or contexts
- Check for pattern reuse vs one-off implementations
- Identify areas where the project contradicts its own established patterns

---

## 3. Finding Standards

Rate every finding by user impact. Anchor each finding to specific files or
screens.

See the **Examples** section of the language file.

---

## 4. What to Look For

Apply each category where relevant to the project's UI surface.

### General

- **Visual consistency** — do similar elements look and behave the same
  across the project? Are colours, spacing, typography, and sizing coherent?
- **Component deduplication** — are there visually similar components that
  could be consolidated into a shared pattern?
- **Information hierarchy** — is the most important content emphasised? Can
  users quickly identify what matters on each screen?
- **User flow efficiency** — can users accomplish common tasks without
  unnecessary steps? Are there dead ends or confusing navigation paths?
- **Data presentation** — are lists, tables, and data displays appropriate
  for the content? Are large datasets paginated or virtualized?
- **State coverage** — are loading, empty, error, and success states handled
  for every data-dependent view?
- **Feedback and affordances** — do interactive elements look interactive?
  Do actions provide confirmation or feedback? Are destructive actions
  guarded with appropriate confirmation?
- **Navigation** — is the navigation structure intuitive? Can users always
  tell where they are and how to get back?
- **Form design** — are forms logically ordered? Do they provide validation
  feedback inline? Are labels clear?
- **Responsive behaviour** — does the UI adapt appropriately to different
  sizes or contexts?
- **Accessibility** — can all users interact with the project regardless of
  ability? Are there barriers for screen reader, keyboard-only, or
  low-vision users?

Then apply the **Checks** section of the language file.

---

## 5. Output Format

### 5a. UI Inventory

A brief catalog of the project's UI surface:
- Key screens, views, or commands
- Navigation structure
- Major UI patterns and components in use
- Overall consistency assessment

### 5b. Findings by Impact

Group findings into three tiers:

- **`high`** — users are likely confused, blocked, or making errors
- **`medium`** — noticeable friction or inconsistency that degrades quality
- **`low`** — polish opportunity; small improvement to overall feel

Each finding should include:
- **What:** clear description of the issue
- **Where:** specific screens, files, or flows affected
- **User impact:** what the user experiences as a result
- **Suggestion:** how to fix it (at the design level, not code)

### 5c. Improvement Roadmap

Organise improvements into three phases:

1. **Quick wins** — small inconsistencies that can be fixed rapidly
2. **Systematic improvements** — patterns to apply across multiple screens
3. **Design system work** — foundational changes that establish reusable
   patterns for long-term consistency

---

## 6. Agent Team Guidance

- **Default: single-pass.** Most projects should be handled in one
  sequential pass.
- **Teams:** only consider splitting work if the project has distinct
  product sections with separate UI surfaces.
- **Max agents:** 2. One per product section. The lead synthesises findings
  and identifies cross-section inconsistencies.
- **Never** use agents just to organise your own thinking.

---

## 7. Guardrails

- **User impact, not personal preference.** Findings must be grounded in
  usability principles, not aesthetic preference. "I don't like this colour"
  is not a finding; "Low contrast ratio makes this text hard to read" is.
- **No implementation.** Describe what should change at the design or UX
  level, but do not write code. Keep suggestions at the interaction level.
- **Cite files and screens.** Every finding must reference specific files,
  components, or screens. Do not make abstract claims.
- **Be proportional.** A small project with five screens does not need the
  same depth as a large application. Scale your review to the project's
  complexity.
- **Judge against the project's own standards.** Identify where the project
  is inconsistent with itself, rather than imposing external design systems.
  The project's existing best patterns set the bar.
