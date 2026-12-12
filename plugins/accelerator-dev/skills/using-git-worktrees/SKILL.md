---
name: using-git-worktrees
description: Isolate feature work in a worktree. Use when the current workspace must stay clean, or before executing a plan.
---

# using git worktrees

Detect isolation first. Then create the worktree with plain git, in the user's chosen location.

## 0. Detect

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" && pwd -P)
REPO_ROOT=$(git rev-parse --show-toplevel)
BRANCH=$(git branch --show-current)
```

Submodule? `git rev-parse --show-superproject-working-tree` returns a path. Treat as a normal repo.

`GIT_DIR != GIT_COMMON` and not a submodule? Already in a worktree. Check ownership:

```bash
git worktree list --porcelain
```

Reuse only when the path and branch belong to the current task. Else ask the user. Never reuse another task's checkout.

Normal repo? Ask consent before creating a worktree, unless the user already stated a preference.

## 1. Create

Use plain `git worktree add`. Native tools (`EnterWorktree`, `--worktree`, subagent isolation) choose their own
folder and ignore the user's location. Use one only when the user asks for it.

Directory order:
1. Location the user set in their `CLAUDE.md` or `AGENTS.md`.
2. Default `~/wt/<repo>/<task-slug>`.

Set both variables before creating:

```bash
path=<selected directory>/<task-slug>
BRANCH_NAME=<branch>
```

Destination inside the repo? Check the selected path only:

```bash
git check-ignore -q "$path"
```

Not ignored? Add it to `.gitignore` and commit first. Destination outside the repo? Skip this check.

```bash
git worktree add "$path" -b "$BRANCH_NAME" && cd "$path"
```

Creation failed? Stop. Report the error. Do not edit the original checkout unless the user explicitly authorizes in-place work.

## 2. Setup

Install the project's dependencies in the new worktree, so the baseline tests in step 3 can run there. Run only
the lines whose file exists.

```bash
[ -f package.json ] && npm install
[ -f Cargo.toml ] && cargo build
[ -f requirements.txt ] && pip install -r requirements.txt
[ -f pyproject.toml ] && poetry install
[ -f go.mod ] && go mod download
```

## 3. Baseline

Run the project tests. Fail? Report and ask. Pass? Report ready.

```
Worktree ready at <path>
Tests passing (<N> tests, 0 failures)
Ready to implement <feature>
```

## 4. Finish

Remove only the worktree this task created.

```bash
cd "$REPO_ROOT"
git worktree remove "$path"
git branch -d "$BRANCH_NAME"
git worktree prune
git worktree list
```

Dirty worktree? Do not remove. Ask the user. Stale worktrees from other tasks? Report, never delete.

## Rules

- User's location beats native tools. Default `~/wt/<repo>/<task-slug>`.
- Unignored in-repo directory commits the whole tree. Verify.
- Dirty baseline makes later failures ambiguous. Test first.
- No `package.json` or `Cargo.toml`? Skip install.
- Finish only what you created.

## Example

Task: "add retry with backoff, and keep my checkout clean". The user's `AGENTS.md` puts worktrees in `~/wt/shop`.

- Detect: `GIT_DIR` equals `GIT_COMMON`, so this is a normal repo. The user asked for isolation: consent given.
- Create: `path=~/wt/shop/retry-backoff`, `BRANCH_NAME=feat/retry-backoff`. Outside the repo, so no ignore check.
  `git worktree add "$path" -b "$BRANCH_NAME" && cd "$path"`.
- Setup: only `package.json` exists, so `npm install`.
- Baseline: `npm test` passes. Report `Worktree ready at ~/wt/shop/retry-backoff`.
- Finish, after the merge: the worktree is clean, so remove it and its branch.
