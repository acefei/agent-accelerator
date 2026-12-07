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
BRANCH=$(git branch --show-current)
```

Submodule? `git rev-parse --show-superproject-working-tree` returns a path. Treat as a normal repo.

`GIT_DIR != GIT_COMMON` and not a submodule? Already in a worktree. Report path and branch. Skip to step 2. Do not create another.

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

Must be ignored:

```bash
git check-ignore -q .worktrees || git check-ignore -q worktrees
```

Not ignored? Add it to `.gitignore` and commit first.

```bash
git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

Permission error? Say the sandbox blocked it. Work in place.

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

## Rules

- Native tool beats `git worktree add`.
- Unignored directory commits the whole tree. Verify.
- Dirty baseline makes later failures ambiguous. Test first.
- No native tool? Git fallback.
- No `package.json` or `Cargo.toml`? Skip install.
