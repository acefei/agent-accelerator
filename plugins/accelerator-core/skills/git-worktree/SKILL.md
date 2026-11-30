---
name: git-worktree
description: Use a git worktree instead of a new branch in the current checkout when work must run beside other work — parallel tasks or agents, a long build that must keep running, comparing two versions side by side, an isolated AI experiment, or one change across several repos. Also use to list, audit or clean up worktrees, and before `git checkout -b`, `git switch`, or `git stash` in a checkout that may be in use.
---

# Git worktree

One task, one worktree. The checkout you are in keeps its branch, often a feature branch. Never switch it.

## When

| Need | Worktree |
|---|---|
| Parallel task or agent | new branch |
| Long build must keep running | new branch; build there, edit elsewhere |
| Compare two versions | `--detach` at the other ref, read only |
| AI experiment | `--detach`; discard or turn into a branch |
| Change across repos | same `<task>` in each repo |

## Layout

All worktrees live under one root, never inside a repo:

```
~/wt/<task>/<repo>
```

`<task>` is short kebab-case, the ticket key if there is one. A multi-repo task is one folder.

## Create

```bash
repo=$(basename "$(git rev-parse --show-toplevel)")
wt=~/wt/<task>/$repo
base=$(git rev-parse --abbrev-ref @{upstream})     # e.g. origin/feature/x; none: ask
git worktree list                                  # task has one already? reuse it
git fetch origin
git worktree add -b <branch> "$wt" "$base"         # change
git worktree add --detach "$wt" <ref>              # compare / experiment
```

- Base = the branch the task builds on: the current feature branch by default, `main` only when the task targets it. Use the remote ref, not a stale local branch.
- Branch name: follow the repo's convention.
- A new worktree has tracked files only. Install or copy gitignored build inputs it needs.

## Rules

- Work only in `$wt`. Use absolute paths.
- Never `git stash`: all worktrees share one stash. Commit WIP instead.
- Refs, config and remotes are shared too. Never move or delete a branch another worktree has checked out.
- A branch can be checked out in one worktree only.

## Finish

Clean up in the same session the task ends.

```bash
git -C "$wt" status --short   # must be empty: commit and push first
git worktree remove "$wt"     # refuses when dirty: that is the guard
git branch -d <branch>        # refuses when unmerged: push or ask
rmdir ~/wt/<task> 2>/dev/null || true
git worktree prune
```

- Never `rm -rf` a worktree.
- `remove --force` or `branch -D` only when the user says discard, or for a detached experiment with nothing to keep.
- Remove only worktrees you created. If the user wants one kept, report its path.

## Audit

At session start, or when asked to clean up:

```bash
git worktree list --porcelain           # "prunable" = folder gone: git worktree prune
git branch --merged <base>              # per base (feature or main): remove worktree + branch
ls ~/wt                                 # empty task folders: rmdir
```

Report what is stale. Ask before removing anything you did not create.
