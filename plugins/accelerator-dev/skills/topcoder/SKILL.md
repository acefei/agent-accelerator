---
name: topcoder
description: Use when starting to write, fix, refactor or optimize code. Skip planning, research, explanations and read-only reviews.
---

# topcoder

## Purpose

Ship the smallest change that proves the requested behavior. Correctness and runtime limits come before style.

## Instructions

1. Define the observable result, inputs and constraints. State assumptions or ask about missing bounds. For a bug, reproduce it with a failing test first.
2. Check callers, tests, exports and configuration. Fix the shared cause once. Prefer deletion, existing code, platform APIs and installed dependencies over new layers or packages.
3. Match local idioms. Split by responsibility, not line count. Avoid speculative interfaces, pass-through wrappers, unused options and needless conversions. Comment only non-obvious reasons.
4. Preserve compatibility, validation and error handling. Test each risky branch or write. Check races, unbounded growth and repeated queries under realistic load.
5. Verify the result in the target runtime. Review correctness, safety, load, tests and performance before polish. Report gaps and risks.

Read only the guides the change needs:

- Algorithms, numerical limits or speed claims: [budgets and measurement](references/algorithms.md).
- Parsers, complex input boundaries or non-trivial algorithms: [edge cases and independent tests](references/testing.md).
- Features or refactors affecting an interface: [design and end-to-end checks](references/design.md).

## Examples

- A dependency would replace a small standard-library call: keep the standard library unless the package solves a demonstrated gap.

## Limitations

State any `shortcut: <limit>, <upgrade trigger>`. Never cut trust-boundary checks, data-loss protection, security, accessibility or requested scope.
