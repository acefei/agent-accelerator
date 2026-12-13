---
name: requesting-code-review
description: Get an independent review before issues cascade. Use after a task, a major feature, or before merge.
---

# requesting code review

Dispatch a reviewer with crafted context. Never the session history: a reviewer that saw your reasoning inherits
your blind spots.

The commands below only find what to review. The review itself is done by the subagent you dispatch with
[code-reviewer.md](code-reviewer.md).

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

- Default branch is not `main`? `git symbolic-ref --short refs/remotes/origin/HEAD` names it; use that.
- No remote? Use the commit the task started from. Unknown? Ask.
- Empty diff and no untracked files? Nothing to review. Say so and stop.

2. Dispatch a `general-purpose` subagent. Fill [code-reviewer.md](code-reviewer.md):
- `DESCRIPTION`: what changed, in two or three lines.
- `PLAN_OR_REQUIREMENTS`: the task, issue or plan, verbatim where you can.
- `BASE_SHA`: from step 1.

3. Act on the report:
- Critical: fix now.
- Important: fix before proceeding.
- Minor: note.
- Reviewer wrong: push back with evidence: file, line, test output.

4. Fixed a Critical or Important issue? Review again with the same `BASE_SHA`. Done when the assessment is "Yes",
or "With fixes" and only Minor issues remain.

Review early. Review often.

## If it fails

- The subagent returns nothing, stops early, or reviews the wrong range: dispatch once more with the range and
  file list stated. Fails again: tell the user what you sent and what came back.
- The reviewer says the diff is too large, or skips files: split by directory or commit, one review per part.
- The report asks for work outside the task: list it for the user. Do not widen the task on your own.

## Example

Task: "retry 5xx responses with backoff in the HTTP client". Two commits, plus an untracked test file.

1. `git diff --stat "$BASE_SHA"` shows `http_client.py` and `config.py`; `git status --short` shows
   `?? tests/test_retry.py`.
2. Dispatch with `DESCRIPTION` "Retry 5xx and timeouts up to 3 times with exponential backoff", the issue text as
   `PLAN_OR_REQUIREMENTS`, and `BASE_SHA`.
3. Report: Important, `http_client.py:88` retries POST, which is not idempotent. Fix: retry only idempotent methods,
   and add a test. Minor: the retry count is a magic number. Note it.
4. Review again: assessment "Yes". Proceed.
