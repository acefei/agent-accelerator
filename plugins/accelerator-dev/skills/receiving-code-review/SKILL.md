---
name: receiving-code-review
description: Evaluate review feedback before implementing. Use when feedback is unclear, questionable, or conflicts with the codebase.
---

# receiving code review

Verify before implementing. Ask before assuming. Correctness beats comfort.

## Procedure

1. Read all feedback. No reaction.
2. Restate the requirement, or ask. Clarify unclear items first. Ask about ALL unclear items before implementing any. Items may be related; partial understanding means a wrong fix.
3. Verify each item against the codebase: correct for THIS codebase? breaks existing behavior? why was it done this way? all platforms? full context?
   - Reviewer wrong: push back with technical reasoning.
   - Your pushback wrong: "Checked [X]. It does [Y]. Fixing." No apology, no defense.
   - Cannot verify: say what you need.
   - Conflicts with an earlier decision: ask the user.
4. Implement one item at a time, in order: blocking, simple, complex. Test each. No regressions.
5. Acknowledge with "Fixed. [what changed]." or just show the code. No thanks.

## Never

"You're absolutely right!", "Great point!", gratitude or apology theater, "Let me implement that now" before verification. Instead: state the fix, ask the question, or push back with evidence.

## YAGNI

Reviewer says "implement it properly"? Grep for real usage. Unused? Remove it. Used? Implement it.

## GitHub

Reply in the inline thread, not a top-level comment. Draft the reply, show its text and target thread, and wait for user confirmation before posting. `gh api` defaults to GET, so pass `--method POST`, real IDs, and a body:

```bash
gh api --method POST \
  repos/$OWNER/$REPO/pulls/$PR/comments/$COMMENT_ID/replies \
  -f body='Fixed in <sha>: <what changed>.'
```
