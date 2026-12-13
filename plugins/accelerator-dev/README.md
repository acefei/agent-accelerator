# accelerator-dev

Developer workflow skills for the **agent-accelerator** marketplace.

| Skill | Use when |
|-------|----------|
| `systematic-debugging` | Kernel, Xen, KVM, VMware, Windows, and other host or guest crashes, hangs, performance regressions, or unexpected behavior. |
| `requesting-code-review` | Completing a task, shipping a major feature, or before merge. |
| `receiving-code-review` | Handling review feedback with verification, not performative agreement. |
| `git-commit` | Committing: Conventional Commits 1.0.0 message, one logical change per commit, no agent footer or co-author trailer. |
| `topcoder` | Any coding task: pin the problem, budget complexity, list edge cases, check against a brute-force oracle, then make the smallest complete change. Sections apply by task type, so small edits stay cheap. |
| `using-git-worktrees` | Starting isolated feature work; detects existing isolation, then creates a git worktree in the user's chosen location (default `~/wt/<repo>/<task>`). |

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
│   ├── requesting-code-review/SKILL.md
│   ├── requesting-code-review/code-reviewer.md
│   ├── systematic-debugging/SKILL.md
│   ├── topcoder/            # SKILL.md, evals/evals.json
│   └── using-git-worktrees/SKILL.md
├── LICENSE
└── README.md
```

## Tests

`topcoder` has a reviewed Tier 3 smoke case in `evals/evals.json`. A PR change inside its directory automatically
tests it with OpenCode on NVIDIA Build, with and without its guidance. The other developer skills are outside
the selected CI test set. There is no manual action. See
[the contribution guide](../../CONTRIBUTING.md#automatic-tier-3-tests) for details.

## Attribution

Skills adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills), pinned at commit `22f0b46`, then compressed to the marketplace's terse style. MIT License, Copyright (c) 2025 Jesse Vincent. See [LICENSE](LICENSE).
