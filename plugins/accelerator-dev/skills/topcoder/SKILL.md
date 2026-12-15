---
name: topcoder
description: Use on any coding, CLI, UI, or product task, such as writing, fixing, refactoring, optimizing, reviewing, or choosing a dependency.
---

# topcoder

Correctness and complexity (1-7) come first; simplicity (8) and taste (9) never override them.

| Task | Sections |
|------|----------|
| Trivial edit or dependency change | 8 |
| Bug fix | 3, 5, 7, 8 |
| Refactor | 3, 8, 9 |
| Feature, program, CLI, or UI | 1, 2, 3, 5, 7, 8, 9 |
| Review or audit | 3, 5, 7, 8, 9 |
| Algorithm, parser, numeric, large/slow | 1-9 |

## 1. Pin

- State input, output, constraints; missing bound -> ask, or assume and state.
- Hand-work two samples first; mismatch means misread spec.

## 2. Budget

- Worst-case N: `<=20` exp/bitmask, `500` n^3, `5k` n^2, `1M` n log n, `>=10M` n/streaming.
- Simplest algorithm inside budget, then stop. Over budget: binary search/two pointers, prefix sum/Fenwick, DP, BFS/Dijkstra, hash set.

## 3. Edge cases

- Turn into tests: empty, 1, all-equal, min/max, 0, negatives, duplicates, sorted/reverse, ties, disconnected.

## 4. Oracle

- Non-trivial algorithms: write a slow test-only oracle sharing no helpers; fuzz with seeded random + edges; print seed and shrink failures first.

## 5. Invariants & limits

- Comment loop invariant + termination on non-trivial loops; use half-open `[lo, hi)`.
- Guard overflow and modular multiplies; float tolerance (never `==`); money in integer minor units; time in integer UTC; recursion `>=10k` -> iterate.

## 6. Measure

- Speed claims need a worst-case N run (record N and time); profile first, fix only the hot spot.

## 7. Close out & review

- Hand-trace smallest edge case; report complexity, max verified N, gaps, and risks.
- Review order: correct > safe > holds under load > tested > fast > lean — each with failing case, smallest fix (prefer deletion), and impact.

## 8. Simplicity

- Question existence first; ship the smallest real core; deletion beats addition.
- Reuse ladder: codebase -> stdlib/platform -> installed dep -> minimal new code; no dep for a few lines.
- No speculative layers (single-impl interfaces, pass-through wrappers, unused config, needless conversions); keep native forms and local idioms.
- Clarity over cleverness; split by cohesive job, not line count; comment only why.
- Finish the whole change: check callers, tests, config, exports, and compatibility; fix shared root cause once; preserve validation and error handling.
- Match load/concurrency (races, unbounded growth, N+1, shared state); leave one sharp test per risky branch, parser, write, or fix.
- Shortcuts: `shortcut: <limit>, <upgrade trigger>`. Never cut trust-boundary validation, data-loss protection, security, accessibility, or requested scope.

## 9. Taste

- Classify domain first (CLI, library, service, pipeline, UI); no generic templates or unearned tech.
- One coherent system: one naming/API/layout grammar, one error model, `<=2` nesting layers, matching local idioms.
- Zero slop: plain nouns, verb+object actions, actionable errors (what failed + next step); no buzzwords, placeholders, fake data, or fake confirmations; state assumptions.
- Restraint: one primary job and action per screen/command/module; cut decorative flags, options, and motion.
- Verify end-to-end in the real runtime (errors, edge inputs/viewports, keyboard/a11y); never game checks, report gaps honestly.
