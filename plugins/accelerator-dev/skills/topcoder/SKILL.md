---
name: topcoder
description: General coding rules (pin the problem, budget complexity, cover edge cases, change the least). Use on any coding task, such as writing, fixing, refactoring, optimizing, reviewing, or choosing a dependency.
---

# topcoder

## Pick sections by task

Section 8 applies after the sections your task needs (see the table). It never overrides sections 1-7: a shorter diff that blows the complexity budget or skips an edge case is wrong.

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

- Estimate worst-case N, then take the complexity it allows: N<=20 exponential or bitmask, 500 n^3, 5k n^2, 1M n log n, >=10M n or streaming.
- Pick the simplest algorithm inside the budget. Once inside it, stop optimizing.
- Over budget? Sorted input: binary search or two pointers. Range queries: prefix sums or Fenwick tree. Repeated subproblems: DP or memo. Shortest path: BFS or Dijkstra. Membership: hash set.

## 3. List edge cases before code

- Empty, one element, all equal, max size, min/max values, zero, negatives, duplicates, sorted, reverse-sorted, ties, disconnected.
- Each entry becomes a test input; do not keep the list in your head.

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

## 6. Measure

- A speed claim needs a run at worst-case N on generated input. Record N and the time. Profile first; fix only the measured hot spot.

## 7. Close out

- Hand-trace the smallest edge case through the final code once.
- Report time and space complexity and the largest N you verified.
- Say what you did not verify or skipped on purpose, and any risk the user must know, in one or two lines.

## 8. Smallest complete change

- Before you edit, list every place the change must reach: callers, tests, fixtures, config, exports.
- Bug fix: grep every caller of the function you touch. Fix the shared code once.
- Take the first option that fully works: reuse a helper already in the codebase, then the standard library or platform feature, then an installed dependency, then new code.
- Never add a dependency for a few lines.
- Code you move or merge keeps its validation and error handling.
- A shortcut with a known limit gets a one-line comment: `shortcut: <the limit>, <when to upgrade>`.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the user asked for.
