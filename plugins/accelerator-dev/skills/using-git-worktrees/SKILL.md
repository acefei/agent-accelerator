---
name: using-git-worktrees
description: Isolate feature work in a worktree. Use when the current workspace must stay clean, or before executing a plan.
---

# using git worktrees

Detect isolation first. Prefer native tools. Then git. Never fight the harness.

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

### Native tool first

`EnterWorktree`, `WorktreeCreate`, `/worktree`, or `--worktree`? Use it. Skip to step 2.

### Git fallback

Only with no native tool.

Directory order:
1. User preference.
2. Existing `.worktrees/` (preferred) or `worktrees/`.
3. Default `.worktrees/` at the project root.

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

- Native tool beats `git worktree add`.
- Unignored directory commits the whole tree. Verify.
- Dirty baseline makes later failures ambiguous. Test first.
- No native tool? Git fallback.
- No `package.json` or `Cargo.toml`? Skip install.
- Finish only what you created.
