---
name: systematic-debugging
description: Find root cause before any fix. Use for bugs, test failures, or unexpected behavior.
---

# systematic debugging

No fix without root cause. Symptom fix = failure.

## 1. Root cause

- Read the error exact: full stack, line, path, code.
- Reproduce. Always, intermittent, or unknown.
- Check recent changes: diff, deps, config, environment.
- Trace the bad value upstream to its source. See [root-cause-tracing.md](root-cause-tracing.md).

Multi-component system? Log input, output, config, and state at each boundary. Run once. Find the failing layer. Inspect that layer.

## 2. Pattern

- Find working code that is similar.
- Read the reference complete. No skimming.
- List every difference. No "that cannot matter".
- Check dependencies, config, assumptions.

## 3. Hypothesis

- One hypothesis: "X is cause because Y". Write it.
- Test the smallest change. One variable.
- Works? Phase 4. Fails? New hypothesis. Never stack fixes.
- Do not know? Say so. Ask or research.

## 4. Fix

- Failing test first. Simplest reproduction.
- One fix at root cause. No unrelated cleanup.
- Run focused proof and the nearest gate. Confirm output before claiming success.
- See [defense-in-depth.md](defense-in-depth.md) and [condition-based-waiting.md](condition-based-waiting.md).

Three or more fixes failed? Stop. Question the architecture. Discuss with the user before fix four.

## Red flags

"Quick fix now", "probably X", "one more try", "skip the test", fixes that reveal new problems elsewhere, fixes proposed before tracing data. Stop. Back to phase 1.

## Signals

"Is that not happening?" You assumed. "Stop guessing" You skipped evidence. "Ultra-think" Question fundamentals.

## No root cause

Environmental, timing, or external? Document evidence. Add handling: retry, timeout, error. Add monitoring. 95% of "no root cause" is incomplete investigation.
