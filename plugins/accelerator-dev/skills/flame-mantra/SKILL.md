---
name: flame-mantra
description: Use for everyday refactoring, cleanup, or code-size reduction — delete dead code, collapse redundant abstractions, merge duplicate paths, and drop unused dependencies without changing behavior.
---

# flame mantra

Delete half the code without breaking anything. Half is the ambition, not a quota: a target that large forces out whole layers instead of trimmed lines. Preserving every supported behavior is the hard requirement.

## 1. Baseline

- Audit the whole repo unless the user narrows scope. Outside the scope, list candidates instead of cutting.
- Measure hand-written LOC, files, dependencies, and shipped bundle or binary size. Exclude generated files, lockfiles, and vendored code, and say so in the report.
- Before editing, save the baseline to disk: tests, type check, lint, build, and user-visible output (API responses, CLI output, rendered docs). List pre-existing failures; do not hide them.
- Missing coverage does not prove code dead: uncovered code is dead or untested. Before changing uncovered live code, add a characterization test of what it does today, and show it fails when you break the code on purpose.

## 2. Go after whole layers

- Start with the biggest plausible cuts: dead modules, unused dependencies or ones the stdlib covers, config and flags nobody reads, scaffolding for futures that never arrived, "just in case" paths.
- Collapse pass-through layers and single-use abstractions that own no policy, lifecycle, or contract.
- Consolidate paths only when they behave the same across supported inputs; reuse the simplest existing implementation.
- Treat finder output (`vulture`, `knip`, `depcheck`, `deadcode`, compiler warnings) as candidates, not proof. Prefer finders already in the toolchain.
- Before calling a path dead, trace public exports, routes, commands, jobs, packaging entry points, and build or release scripts. Check config, import side effects, generated code, dynamic imports, reflection, string-keyed registries, templates, serialized names, migrations, and external callers. Search for the name as a string, not just as a symbol.
- Keep code when reachability or equivalence is uncertain; list it as possibly live, with the blocker.
- Ask before deleting public API, user-visible features, migrations, or persistent data, and before changing security, legal, billing, wire-format, file-format, or schema behavior.

## 3. Cut whole things, not lines

- Delete whole files, functions, branches, and dependencies. Never golf: joined lines, stripped comments that are still accurate, and clever one-liners lower LOC without removing anything.
- Follow each cut through to newly unused imports, types, fixtures, config, docs, and stale comments.
- Never hand-edit generated or vendored files; regenerate them after removing their inputs.
- Keep behavior changes out of cleanup. Report bugs you find; fixing them moves the baseline and hides which cut broke what.

## 4. Prove it, batch by batch

- Work on a branch or worktree. One concern per batch, each in its own commit whose message carries the evidence and line count, so `git revert` undoes exactly that cut. Test removals get a separate commit with the reason.
- For each cut, state the claim with evidence: "X is unused because Y", or where its job moved.
- After every batch, rerun the baseline. Tests, types, lint, and build must match it.
- Compare live paths through normal entry points: outputs, errors, exit codes, defaults, side effects, ordering, retries, and compatibility with existing data and config.
- Diff saved output byte-for-byte with `diff` or a hash, not by eye. Normalize timestamps and random IDs first.
- Exercise runtime wiring and packaged entry points that static checks miss.
- Review the diff. Revert any cut that changes behavior, and record why the code was live.
- Never delete or weaken a test to make a cut pass. Remove a test only when it covers only deleted code, and say so. Update tests that touch removed internals; keep their behavior assertions.
- Evidence is command output from this session, not reasoning. No "should", "probably", or "likely" in a result.

## 5. Report

- Table: `area | lines before | lines after | why it was safe`, plus totals for LOC, files, and dependencies.
- Evidence behavior survived: baseline rerun results and output diff or hash.
- Biggest cuts ruled out, possibly-live code left in place, and items awaiting a decision.
- Short of half? Give the real percentage, the next candidates, and what blocks each.
- Bugs found and left for a separate change.
