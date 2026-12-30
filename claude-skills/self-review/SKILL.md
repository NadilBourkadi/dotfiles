---
name: self-review
description: Self-review — alias for /pr-review --fix: review your own branch, fix the worthwhile findings, and stop before pushing
argument-hint: [language]
---

# Self-review

An alias. Invoke the `pr-review` skill with the Skill tool, passing `--fix`
followed by `$ARGUMENTS`, and follow its procedure from there. The ownership
gate, the triage, the fixes and the report are all defined in `pr-review`
(section 7), so they are not repeated here.

Do not review the diff yourself — if the skill can't be invoked, stop and
tell the user.
