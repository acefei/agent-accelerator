---
name: topcoder
description: General coding and product-craft rules (pin the problem, budget complexity, cover edge cases, keep it simple and tasteful). Use on any coding, product, CLI, or UI task, including writing, fixing, refactoring, optimizing, reviewing, choosing dependencies, or cutting bloat and AI slop.
---

# topcoder

## Pick sections by task

Sections 1-7 govern correctness and performance; section 8 governs simplicity; section 9 governs product and code taste. Neither simplicity nor taste overrides correctness: a shorter or cleaner diff that blows the complexity budget or skips an edge case is wrong.

| Task | Apply |
|------|-------|
| Trivial edit (typo, rename, config, comment) | 8 |
| New feature, program, CLI, or UI | 1, 2, 3, 5, 7, 8, 9 |
| Bug fix | 3, 5, 7, 8 |
| Refactor | 3, 8, 9 |
| Review or audit | 3, 5, 7, 8, 9 |
| Add or change a dependency | 8 |
| Algorithm, parser, numeric code, large input, slow code | 1-9 |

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
- On reviews, rank findings by: correct, safe, holds under load, tested, fast, lean. Every finding gives a concrete failing case, the smallest fix (prefer deletion), and the impact if skipped.

## 8. Smallest complete change

The best code is the code never written; every extra line must be read, tested, and maintained.

- Question existence first: ask whether a feature, option, or abstraction needs to exist. A vague request ("build X") gets the smallest real version that does the core job; deletion beats addition.
- Climb the reuse ladder and take the first option that works: a helper or pattern already in the codebase, then the standard library or platform feature, then an installed dependency, then minimal new code. Never add a dependency for a few lines.
- Reject speculative layers: no single-implementation interface, pass-through wrapper, unused config, or needless type conversion. Keep native platform forms and the codebase's existing structure.
- Favor clarity over cleverness: a one-liner that needs decoding is not short. Split by cohesive job, never by line count or single-use helpers. Comment only the why code cannot show.
- Finish the whole change: before editing, list every caller, test, fixture, config, and export, and check what could break users or data. Bug fix: grep every caller and fix the shared root cause once. Preserve validation and error handling when moving or merging code.
- Match real load and test risky logic: judge concurrency and scale against expected load (check-then-write races, unbounded growth, N+1 queries, shared state). Every non-trivial branch, parser, write, or bug fix leaves one sharp test that fails when broken.
- Mark a deliberate shortcut with a one-line comment: `shortcut: <the limit>, <when to upgrade>`. Never cut validation at trust boundaries, error handling that prevents data loss, security, accessibility, or anything the user asked for.

## 9. Product & code taste

Good software feels made for its actual job—coherent, honest, and restrained, never generic AI boilerplate.

- Classify the domain first: let the kind of product dictate the design—a CLI, library, service, data pipeline, or UI each has its own craft. Never stamp generic templates or decorative tech onto the wrong domain.
- Keep one coherent system: one naming convention, one API or layout grammar, one error model, and shallow nesting (at most two layers deep). Match surrounding idioms instead of mixing styles.
- Ship the real thing, zero slop: use plain language everywhere—nouns for things and headings, verb + object for actions and commands, actionable errors (what failed and what to do next). No buzzwords, invented data, placeholder text, or fake confirmations; mark assumptions explicitly.
- Practice restraint around one primary flow: every screen, command, or module has one clear job and one obvious primary action. Cut decorative flags, animations, or options that do not serve the job.
- Verify end-to-end in the real runtime: exercise the built program, CLI, or UI as a real user—real execution, error paths, edge inputs or viewports, and keyboard/accessibility where applicable. Never game checks or hide failures; report open gaps or waivers honestly.
