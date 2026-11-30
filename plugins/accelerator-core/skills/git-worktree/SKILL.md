---
name: git-worktree
description: Use a git worktree instead of a new branch in the current checkout when work must run beside other work — parallel tasks or agents, a long build that must keep running, comparing two versions side by side, an isolated AI experiment, or one change across several repos. Also use to list, audit or clean up worktrees, and before `git checkout -b`, `git switch`, or `git stash` in a checkout that may be in use.
---

# Git worktree

One task, one worktree. The current checkout, main or feature branch, never switches branch.

## When

- Parallel tasks or agents.
- A long build must keep running.
- Compare two versions side by side.
- An AI experiment you may throw away.
- One change across several repos.

## Create

- Path: `~/wt/<task>/<repo>`, never inside a repo. `<task>` = short kebab-case or the ticket key.
- Reuse the task's worktree if `git worktree list` shows one.
- Change: new branch from the fetched remote base. If the user didn't say which base, ask — don't assume `main`. Follow the repo's branch naming.
- Compare or experiment: detached at the ref.
- Install or copy the gitignored build inputs it needs.

## Rules

- Work only in the worktree. Use absolute paths.
- Never `git stash`: all worktrees share it. Commit WIP.
- Never move or delete a branch another worktree has checked out.

## Finish

Clean up in the session the task ends.

- Commit and push. Then `git worktree remove`, `git branch -d`, remove the empty task folder, `git worktree prune`.
- Never `rm -rf` a worktree.
- `--force` or `branch -D` only when the user says discard, or for a detached experiment with nothing to keep.
- Remove only worktrees you created. If the user keeps one, report its path.

## Audit

At session start, or when asked to clean up:

- Find prunable worktrees, branches merged into their base, and empty folders under `~/wt`.
- Report them. Ask before removing anything you did not create.
