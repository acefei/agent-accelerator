---
name: topcoder
description: Use for coding, CLI, UI and product tasks, including writing, fixing, refactoring, optimizing, reviewing code and choosing dependencies.
license: MIT
metadata:
  author: Fei Su <1448772+acefei@users.noreply.github.com>
  tags: software-engineering
---

# topcoder

## Purpose

Correctness and complexity (1-7) come first; simplicity (8) and taste (9) never override them.

## Requirements

Identify the task and what observable result would prove it works. For a fix, start with a failing case.

## Instructions

Use only the sections that apply to the task.

| Task | Sections |
|------|----------|
| Trivial edit or dependency change | 8 |
| Bug fix | 3, 5, 7, 8 |
| Refactor | 3, 8, 9 |
| Feature, program, CLI, or UI | 1, 2, 3, 5, 7, 8, 9 |
| Review or audit | 3, 5, 7, 8, 9 |
| Algorithm, parser, numeric, large/slow | 1-9 |

### 1. Pin

- State input, output, constraints; missing bound -> ask, or assume and state.
- Hand-work two samples first; mismatch means misread spec.

### 2. Budget

- Derive time and space budgets from worst-case input and runtime constraints.
- Choose the simplest algorithm within budget. Measure before optimizing.

### 3. Edge cases

- Test empty, single-element and maximum-size inputs, all-equal values, min/max values, zero, negatives, duplicates, sorted/reverse order, ties, disconnected graphs.

### 4. Oracle

- Non-trivial algorithms: write a slow test-only oracle sharing no helpers; fuzz with seeded random + edges; print seed and shrink failures first.

### 5. Invariants & limits

- Comment loop invariant + termination on non-trivial loops; use half-open `[lo, hi)`.
- Guard overflow and modular multiplies; float tolerance (never `==`); money in integer minor units; time in integer UTC; recursion `>=10k` -> iterate.

### 6. Measure

- Speed claims need a worst-case N run (record N and time); profile first, fix only the hot spot.

### 7. Close out & review

- Hand-trace smallest edge case; report complexity, max verified N, gaps, and risks.
- Review order: correct > safe > holds under load > tested > fast > lean — each with failing case, smallest fix (prefer deletion), and impact.

### 8. Simplicity

- Question existence first; ship the smallest real core; deletion beats addition.
- Reuse ladder: codebase -> stdlib/platform -> installed dep -> minimal new code; no dep for a few lines.
- No speculative layers (single-impl interfaces, pass-through wrappers, unused config, needless conversions); keep native forms and local idioms.
- Clarity over cleverness; split by cohesive job, not line count; comment only why.
- Finish the whole change: check callers, tests, config, exports, and compatibility; fix shared root cause once; preserve validation and error handling.
- Match load/concurrency (races, unbounded growth, N+1, shared state); leave one sharp test per risky branch, parser, write, or fix.
- Shortcuts: `shortcut: <limit>, <upgrade trigger>`. Never cut trust-boundary validation, data-loss protection, security, accessibility, or requested scope.

### 9. Taste

- Classify domain first (CLI, library, service, pipeline, UI); no generic templates or unearned tech.
- One coherent system: one naming/API/layout grammar, one error model, `<=2` nesting layers, matching local idioms.
- Zero slop: plain nouns, verb+object actions, actionable errors (what failed + next step); no buzzwords, placeholders, fake data, or fake confirmations; state assumptions.
- Restraint: one primary job and action per screen/command/module; cut decorative flags, options, and motion.
- Verify end-to-end in the real runtime (errors, edge inputs/viewports, keyboard/a11y); never game checks, report gaps honestly.

## Examples

- A parser drops the last field: reproduce with `a,`, expect two fields, then test the fix on empty and quoted inputs.
- A dependency would replace a small standard-library call: keep the standard library unless the new package solves a demonstrated gap.

## Limitations

When the target runtime is unavailable, distinguish local measurements from estimates. Do not claim a production speedup.

## Troubleshooting

If the oracle and implementation disagree, shrink the failing input and check it by hand before changing either.
