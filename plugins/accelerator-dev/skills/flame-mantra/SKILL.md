---
name: flame-mantra
description: Use for everyday refactoring, cleanup, or code-size reduction — delete dead code, redundant abstractions, and unused dependencies without changing behavior.
---

# flame mantra

Cut what does not earn its place. Preserve every supported behavior. Half is the ambition, not a quota.

## 1. Measure first

- Count hand-written LOC, files, and dependencies. Exclude generated files, lockfiles, and vendored code.
- Capture baseline tests, build output, and user-visible output (API responses, CLI output, rendered docs) to disk.
- Run affected checks before editing. What no test covers is not dead code: add a focused test or a reason before touching it.

## 2. Find real cuts

- Audit whole repo unless user narrows scope. Trace public exports, routes, commands, jobs, and build or release scripts.
- Check dynamic imports, config, side effects, generated code, and external callers before calling a path dead.
- Go biggest first: dead modules, unused dependencies, scaffolding for futures that never arrived.
- Collapse pass-through layers and single-use abstractions when they own no policy, lifecycle, or contract.
- Consolidate paths only when they behave the same across supported inputs. Reuse the simplest existing implementation.
- Follow each cut through to newly unused imports, types, fixtures, and config.
- Keep code when reachability or equivalence is uncertain.
- Ask before deleting public API, migrations, persistent data, or anything user did not mention.

## 3. Prove behavior survives

- State why each cut is unreachable or where its responsibilities go.
- Compare live paths through normal entry points: outputs, errors, defaults, side effects, ordering, retries, and compatibility with existing data and configs.
- Where output is diffable, compare byte-for-byte with `diff` or a hash, not by eye.
- Update tests that reference removed internals; keep their behavior assertions.
- Exercise runtime wiring and packaged entry points when static checks miss them.

## 4. Ship small and reversible

- One coherent cut per commit. Each batch leaves tests green and can be reverted alone.
- After every batch, run tests and compare saved output against baseline.
- Use a dead-code finder, dependency checker, or coverage run to prove "unused", then confirm by building.
- Never delete tests to make deletion pass.

## 5. Report

- Net reduction: LOC, files, and dependencies removed (`before -> after`).
- Evidence behavior survived: tests, build, output diff or hash.
- Biggest cuts ruled out and why.
