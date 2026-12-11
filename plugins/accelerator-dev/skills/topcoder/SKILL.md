---
name: topcoder
description: General coding rules (pin the problem, budget complexity, cover edge cases, change the least). MUST be invoked first, before writing or changing any code, even a small function or one-line refactor - whenever the user asks to write, implement, fix, refactor, optimize, review, or choose a dependency.
---

# topcoder

General coding rules for any scenario. Analyze the problem, budget the complexity, check against a slow oracle, then ship the smallest complete change.

Priority: sections 1-7 (algorithm rules) come first. Section 8 (smallest change) never overrides them: a shorter diff that blows the complexity budget or skips an edge case is wrong.

Scope: problem analysis, complexity, edge cases, numeric limits, measurement, change size, dependencies.

## Pick sections by task

| Task | Apply |
|------|-------|
| Trivial edit (typo, rename, config, comment) | 8 |
| New feature or logic | 1, 2, 3, 5, 7, 8 |
| Bug fix | 3, 5, 7, 8 |
| Refactor | 3, 8 |
| Review | 3, 5, 8 |
| Add or change a dependency | 8 |
| Algorithm, parser, numeric code, large input, slow code | 1-8 |

## 1. Pin the problem

- Write input, output, and constraints in three lines.
- A bound is missing (max n, value range, time limit)? Ask. If you cannot ask, assume a number and state it.
- Work two sample cases by hand before you code. A mismatch means you misread the spec.

## 2. Budget from constraints

- Estimate worst-case N, then take the complexity it allows:

| N | Allowed |
|---|---------|
| up to 20 | exponential, bitmask |
| up to 500 | O(n^3) |
| up to 5,000 | O(n^2) |
| up to 1,000,000 | O(n log n) |
| 10,000,000 or more | O(n), streaming |

- Pick the simplest algorithm inside the budget. Once inside it, stop optimizing.
- Over budget? Match the structure: sorted input, binary search or two pointers; range queries, prefix sums or a Fenwick tree; repeated subproblems, DP or memo; shortest path, BFS or Dijkstra; membership, a hash set.

## 3. List edge cases before code

- Empty, one element, all equal, max size, min and max values, zero, negatives, duplicates, sorted, reverse-sorted, ties, disconnected.
- Each entry is an input for the test or check you write. Do not keep the list only in your head.

## 4. Build a brute-force oracle

- For a non-trivial algorithm, write the obviously correct slow version first. Keep it in the test code, not in production.
- Compare fast and slow on seeded random small inputs plus the edge list. Print the seed on failure.
- Shrink a failing input to the smallest case before you debug.
- The oracle shares no helper with the fast path.

## 5. State invariants and limits

- Write the loop invariant and the termination measure in one comment on each non-trivial loop or recursion.
- Pick one range convention, half-open `[lo, hi)`, and use it everywhere. Check the first and last iteration for off-by-one.
- Overflow: compute the largest intermediate value and use a type that holds it. Modular math: reduce after every multiply.
- Floats: compare with a tolerance, never `==`. Money: integer minor units. Time: integer UTC.
- Recursion depth can reach 10,000 or more? Iterate or use an explicit stack.

## 6. Measure, do not guess

- A speed claim needs a run at worst-case N on generated input. Record N and the time.
- Profile first. Fix the measured hot spot only.

## 7. Close out

- Hand-trace the smallest edge case through the final code once.
- Report time and space complexity, the largest N you verified, and what you did not verify or skipped on purpose. Name any risk the user must know, in one or two lines.

## 8. Smallest complete change

Applies after the sections your task needs (see the table).

- Before you edit, list every place the change must reach: callers, tests, fixtures, config, exports.
- Bug fix: grep every caller of the function you touch. Fix the shared code once.
- Take the first option that fully works: reuse a helper already in the codebase, then the standard library or platform feature, then an installed dependency, then new code.
- Never add a dependency for a few lines.
- Code you move or merge keeps its validation and error handling.
- A shortcut with a known limit gets a one-line comment: `shortcut: <the limit>, <when to upgrade>`.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the user asked for.
