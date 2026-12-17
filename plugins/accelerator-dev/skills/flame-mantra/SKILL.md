---
name: flame-mantra
description: Use for everyday refactoring, cleanup, simplification, or cutting code size — delete dead code, redundant abstractions, duplicate paths, and unused dependencies without changing behavior.
license: MIT
metadata:
  author: Fei Su <1448772+acefei@users.noreply.github.com>
  tags: refactoring
---

# flame mantra

## Purpose

Delete half the code without breaking anything. **Half is the ambition, not a quota**: a target that large forces out whole layers instead of trimming lines. Every supported behavior must survive.

## Prerequisites

Work on a branch or worktree. Capture the baseline before editing so you can prove a cut is safe.

- Audit the whole repo unless the user narrows scope; list out-of-scope candidates instead of cutting them.
- Scale the ceremony to the scope, not the ambition. For one file or module, run the affected checks, save one output diff, and report a short cut list with evidence and blockers instead of the full table.
- Measure hand-written LOC, files, dependencies, and shipped bundle or binary size. Exclude generated files, lockfiles, and vendored code, and say what you excluded.
- Before editing, save baseline results to disk: tests, type check, lint, build, and user-visible output (API responses, CLI output, rendered docs). Record pre-existing failures so a later batch is not blamed for them.
- Coverage does not prove code is dead. For uncovered live code, add a characterization test of today's behavior and confirm it fails when you deliberately break the code. A deletion is only as safe as the check that catches its regression.
- Treat finder output (dead-code finders, dependency checkers, compiler warnings) as candidates, not proof: they cannot see dynamic access, string lookups, or external callers. Prefer tools already in the repo.

## Instructions

Use the baseline to judge each cut. Keep one concern per commit, carrying the evidence and line count in its message, so `git revert` undoes exactly that cut.

### Go after whole layers

Start with the biggest plausible cuts; small trims rarely expose structure.

- Target dead modules, unused dependencies (including ones the standard library replaces), config and flags nobody reads, scaffolding for futures that never arrived, and "just in case" paths.
- Collapse pass-through layers and single-use abstractions that own no policy, lifecycle, or contract.
- Consolidate paths only when they behave the same across supported inputs; reuse the simplest existing implementation.
- Delete whole files, functions, branches, and dependencies. Never golf lines by joining statements, stripping accurate comments, or writing clever one-liners.
- Follow each cut through to newly unused imports, types, fixtures, config, docs, and stale comments. Regenerate generated or vendored files rather than editing them; the next regeneration or vendor update silently undoes a hand edit.

Before calling a path dead, trace public exports, routes, commands, jobs, packaging entry points, and build or release scripts. Check config, import side effects, generated code, dynamic imports, reflection, string-keyed registries, templates, serialized names, migrations, and external callers. Search for the name as a string, not only as a symbol.

### Prove behavior survives, batch by batch

- For each cut, state the claim and its evidence: "X is unused because Y", or where X's responsibility moved.
- After every batch, rerun the baseline. Tests, type check, lint, and build must match it.
- Compare live paths through normal entry points: outputs, errors, exit codes, defaults, side effects, ordering, retries, and compatibility with existing data and config.
- Where output is diffable, compare byte for byte with `diff` or a hash, not by eye. Normalize timestamps and random IDs first.
- Exercise runtime wiring and packaged entry points that static checks miss.
- Review the diff. Revert any cut that changes behavior, and record why the code was live.
- Keep cleanup behavior-neutral. Report bugs you find instead of fixing them in the same batch; a fix moves the baseline and hides which cut broke what.
- Never delete or weaken a test to make a cut pass: the tests judge "without breaking anything", and a weakened test hides the break. Update tests that touch removed internals and keep their behavior assertions. Remove a test only when it covers only deleted code, and do that in a separate commit with the reason.
- Evidence is command output from this session, not reasoning: runtime wiring, registries, and packaging break in ways that reading code misses. "Should", "probably", and "likely" are not results.

### Report

- Table: `area | lines before | lines after | why it was safe`, plus totals for LOC, files, and dependencies.
- Evidence behavior survived: baseline rerun results and output diff or hash.
- Biggest cuts ruled out, possibly-live code left in place, and items awaiting a decision.
- Short of half? Give the real percentage, the next candidates, and what blocks each.
- Bugs found and left for a separate change.

## Examples

- A command has no direct callers but appears in a plugin manifest. Keep it and test the packaged command.
- Two parsers look identical. Compare empty input, malformed input and error text before sharing one implementation.

## Limitations

Keep code when reachability or equivalence is uncertain; list it as possibly live with the blocker. Ask before deleting public API, user-visible features, migrations, or persistent data, and before changing security, legal, billing, wire-format, file-format, or schema behavior.

## Troubleshooting

If baseline runs disagree, isolate the changing input first. Do not claim equivalence from one matching run.
