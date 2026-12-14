---
name: receiving-code-review
description: Evaluate review feedback before implementing. Use when feedback is unclear, questionable, or conflicts with the codebase.
---

# receiving code review

Verify before implementing. Ask before assuming. Correctness beats comfort.

## Pattern

1. Read all feedback. No reaction.
2. Restate the requirement, or ask.
3. Check it against the codebase.
4. Is it sound for THIS codebase?
5. Respond: technical ack or reasoned pushback.
6. Implement one item at a time. Test each.

## Never

- "You're absolutely right!"
- "Great point!"
- "Let me implement that now" before verification.
- Gratitude or apology theater.

Instead: state the fix, ask the question, or push back with evidence.

## Unclear feedback

Stop. Ask about every unclear item first. Items may be related. Partial understanding = wrong fix.

Example: understand 1, 2, 3, 6. Unclear 4, 5. Say so. Do not implement 1, 2, 3, 6 yet.

## External reviewers

Check: correct for this codebase? breaks existing behavior? why was it done this way? all platforms? full context?

Wrong? Push back with technical reasoning. Cannot verify? Say what you need. Conflicts with an earlier decision? Ask the user.

## YAGNI

Reviewer says "implement it properly"? Grep for real usage. Unused? Remove it. Used? Implement it.

## Order

1. Clarify unclear items.
2. Blocking issues.
3. Simple fixes.
4. Complex fixes.
5. Test each. No regressions.

## Correct feedback

"Fixed. [what changed]." Or just fix it and show the code. No thanks.

## Pushback wrong

"Checked [X]. It does [Y]. Fixing." No apology, no defense, no over-explaining.

## GitHub

Draft the reply, show its text and target thread, and wait for user confirmation before posting.

Reply in the inline thread. `gh api` defaults to GET, so pass `--method POST`, real IDs, and a body:

```bash
gh api --method POST \
  repos/$OWNER/$REPO/pulls/$PR/comments/$COMMENT_ID/replies \
  -f body='Fixed in <sha>: <what changed>.'
```

Not as a top-level comment.
