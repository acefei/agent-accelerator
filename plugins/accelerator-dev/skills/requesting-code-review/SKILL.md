---
name: requesting-code-review
description: Get an independent review before issues cascade. Use after a task, a major feature, or before merge.
---

# requesting code review

Dispatch a reviewer with crafted context. Never the session history.

## When

Mandatory: after each task, after a major feature, before merge.
Optional: stuck, before refactor, after a complex fix.

## How

1. Get the range. Include uncommitted work:

```bash
BASE_SHA=$(git merge-base origin/main HEAD)
git diff --stat "$BASE_SHA"   # committed, staged, unstaged
git status --short            # untracked
```

2. Dispatch a `general-purpose` subagent. Fill [code-reviewer.md](code-reviewer.md) with `DESCRIPTION`, `PLAN_OR_REQUIREMENTS`, `BASE_SHA`.

3. Act on the report:
- Critical: fix now.
- Important: fix before proceeding.
- Minor: note.
- Reviewer wrong: push back with evidence.

Review early. Review often.
