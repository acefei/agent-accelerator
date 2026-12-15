# accelerator-dev

Developer workflow skills for the **agent-accelerator** marketplace.

| Skill | Use when |
|-------|----------|
| `systematic-debugging` | Kernel, Xen, KVM, VMware, Windows, and other host or guest crashes, hangs, performance regressions, or unexpected behavior. |
| `receiving-code-review` | Verify review feedback; draft inline replies and wait for confirmation before posting. |
| `git-commit` | Committing: Conventional Commits 1.0.0 message, one logical change per commit, no agent footer or co-author trailer. |
| `topcoder` | Any coding task: pin the problem, budget complexity, list edge cases, check against a brute-force oracle, then make the smallest complete change. Sections apply by task type, so small edits stay cheap. |
| `using-git-worktrees` | Reuse task-owned isolation or create it at the user's path (default `<primary-checkout>/.git-worktree/<branch>`); preserve the original checkout and require cleanup approval. |

`using-git-worktrees` is the only worktree skill in the marketplace.

## Install

```bash
claude plugin marketplace add acefei/agent-accelerator
claude plugin install accelerator-dev@agent-accelerator
```

Restart Claude Code after install so the plugin loads.

## Layout

```
accelerator-dev/
├── .claude-plugin/plugin.json
├── skills/
│   ├── git-commit/SKILL.md
│   ├── receiving-code-review/SKILL.md
│   ├── systematic-debugging/SKILL.md
│   ├── topcoder/SKILL.md
│   └── using-git-worktrees/SKILL.md
├── LICENSE
└── README.md
```

## Tests

A PR change inside `topcoder` runs SkillEvaluator Tier 1, plus an advisory Tier 3 run reporting whether the
agent opened `SKILL.md`. The other developer skills are covered the same way once they change. See
[the contribution guide](../../CONTRIBUTING.md#automatic-skill-validation) for details.

## Attribution

Skills adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills), pinned at commit `22f0b46`, then compressed to the marketplace's terse style. MIT License, Copyright (c) 2025 Jesse Vincent. See [LICENSE](LICENSE).
