---
name: receiving-code-review
description: Evaluate review feedback before implementing. Use when feedback is unclear, questionable, or conflicts with the codebase.
license: MIT
metadata:
  author: Fei Su (adapted from Jesse Vincent) <1448772+acefei@users.noreply.github.com>
  tags: code-review
---

# receiving code review

## Purpose

Verify before implementing. Ask before assuming. Correctness beats comfort.

## Prerequisites

Read the entire review before responding. Check which revision the reviewer saw.

## Instructions

1. Restate the requirement, or ask. Clarify all unclear items before implementing any; they may be related.
2. Verify each item against the codebase: correct for THIS codebase? breaks existing behavior? why was it done this way? all platforms? full context?
   - Reviewer wrong: push back with technical reasoning.
   - Your pushback wrong: "Checked [X]. It does [Y]. Fixing." No apology, no defense.
   - Cannot verify: say what you need.
   - Conflicts with an earlier decision: ask the user.
3. Implement one item at a time, in order: blocking, simple, complex. Run the relevant tests after each change.
4. Acknowledge with "Fixed. [what changed]." or just show the code. No thanks.

## Limitations

Skip reflexive agreement, gratitude and apology theater. Never promise a fix before verification. State the fix, ask the question, or push back with evidence.

## Troubleshooting

If the reported failure does not reproduce, compare revisions, inputs and platforms. Ask for the missing reproducer rather than guessing.

## Examples

- "Remove the empty-input check": if the parser fails on empty input, show the failing case and explain why the guard stays.
- "Implement it properly": look for real usage. Remove unused code; implement the behavior callers need.

### GitHub reply

Reply in the inline thread, not a top-level comment. Draft the reply, show its text and target thread, and wait for user confirmation before posting. `gh api` defaults to GET, so pass `--method POST`, real IDs, and a body:

```bash
gh api --method POST \
  repos/$OWNER/$REPO/pulls/$PR/comments/$COMMENT_ID/replies \
  -f body='Fixed in <sha>: <what changed>.'
```
