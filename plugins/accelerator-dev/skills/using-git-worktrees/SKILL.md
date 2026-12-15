---
name: using-git-worktrees
description: Isolate feature work in a worktree. Use when the current workspace must stay clean, or before executing a plan.
---

# using git worktrees

Detect isolation first. Use plain Git in the user's chosen location without changing the original checkout.

## 0. Detect

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" && pwd -P)
REPO_ROOT=$(git rev-parse --show-toplevel)
BRANCH=$(git branch --show-current)
```

Submodule? `git rev-parse --show-superproject-working-tree` returns a path; preserve its parent repository too.

`GIT_DIR != GIT_COMMON` and not a submodule? Already in a worktree. Check ownership:

```bash
git worktree list --porcelain
```

Reuse only when the path and branch belong to the current task. Else ask the user. Never reuse another task's checkout.

Normal repo? Ask consent before creating a worktree, unless the user already stated a preference.

- Record the original branch, `git status --porcelain=v1 --untracked-files=all`, and staged and unstaged diffs before setup.
- Preserve existing changes and untracked files; never stash, reset, clean or switch the original checkout to prepare isolation.

## 1. Create

Use plain `git worktree add`. Native tools (`EnterWorktree`, `--worktree`, subagent isolation) choose their own
folder and ignore the user's location. Use one only when the user asks for it.

Directory order:
1. Location the user set in their `CLAUDE.md` or `AGENTS.md`.
2. Default `<primary-checkout>/.git-worktree/<branch>`.

Find the primary checkout with `git worktree list --porcelain`; do not nest a new worktree inside the current linked worktree.
For a bare repository, ask for a location if none is configured.

Set the path and branch before creating; select an explicit base for a new branch:

```bash
path=<selected full path>
BRANCH_NAME=<branch>
BASE=<base-ref>
```

Destination inside the repo? Check the selected path only:

```bash
git check-ignore -q "$path"
```

Run the check from the checkout containing the destination. If it is not ignored, stop and ask whether to add a
local exclude using `git rev-parse --git-path info/exclude` or use another location; never edit or commit `.gitignore`
automatically. Destination outside every checkout? Skip the ignore check.

```bash
# Existing branch, only if not checked out elsewhere:
git worktree add "$path" "$BRANCH_NAME"
# New branch, with an explicit base agreed for the task:
git worktree add -b "$BRANCH_NAME" "$path" "$BASE"
```

Choose one command, not both. Do not force creation, reset an existing branch, or replace a nonempty destination.
Creation failed? Stop and report the error; do not fall back to editing the original checkout.
Verify the new path and branch with `git worktree list --porcelain`, then enter the new worktree.

## 2. Setup

- Use the project's documented setup and lockfile-preserving commands in the new worktree; install only when needed.
- Do not infer the package manager from a manifest alone or upgrade dependencies during setup.
- Check the new worktree's status after setup; report unexpected tracked changes before proceeding.
- Compare the original checkout's branch, status and diffs with the recorded baseline; report differences without reverting another writer's work.
- If Herdr opens the task, pass this verified path explicitly; do not let its worktree command choose another location.

## 3. Baseline

Run the project tests. Fail? Report and ask. Pass? Report ready.

```
Worktree ready at <path>
Tests passing (<N> tests, 0 failures)
Ready to implement <feature>
```

## 4. Finish

- Leave the worktree and branch available unless the user approves cleanup.
- Before removal, confirm it belongs to this task and has no tracked changes, untracked files or unmerged commits.
- Remove only the approved path without force; branch deletion needs separate approval.
- Never run repository-wide pruning or remove another task's checkout.
- Verify remaining worktrees and the original checkout's status after cleanup.

## Example

Task: "add retry with backoff from main, and keep my checkout clean". The user's `AGENTS.md` sets `.git-worktree/<branch>` under the primary checkout.

- Detect: `GIT_DIR` equals `GIT_COMMON`, so this is a normal repo. The user asked for isolation: consent given.
- Create: select `<primary-checkout>/.git-worktree/feat/retry-backoff`, verify it is ignored, then run `git worktree add -b feat/retry-backoff "$path" main`.
- Setup: use the project's documented setup command only if needed.
- Baseline: the original checkout is unchanged and the new worktree's project tests pass; report its full path.
- Finish, after the merge: leave the clean worktree and branch until cleanup is approved.
