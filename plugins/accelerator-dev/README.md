# accelerator-dev

Developer workflow skills for the **agent-accelerator** marketplace.

| Skill | Use when |
|-------|----------|
| `systematic-debugging` | Any bug, test failure, or unexpected behavior, before proposing a fix. |
| `requesting-code-review` | Completing a task, shipping a major feature, or before merge. |
| `receiving-code-review` | Handling review feedback with verification, not performative agreement. |
| `using-git-worktrees` | Starting isolated feature work; detects existing isolation, prefers native tools, then falls back to git worktrees. |

`using-git-worktrees` is the only worktree skill in the marketplace.

## Install

```bash
claude marketplace add agent-accelerator acefei/agent-accelerator
claude plugin install accelerator-dev@agent-accelerator
```

Restart Claude Code after install so the plugin loads.

## Layout

```
accelerator-dev/
├── .claude-plugin/plugin.json
├── skills/
│   ├── receiving-code-review/SKILL.md
│   ├── requesting-code-review/SKILL.md
│   ├── requesting-code-review/code-reviewer.md
│   ├── systematic-debugging/SKILL.md
│   ├── systematic-debugging/root-cause-tracing.md
│   ├── systematic-debugging/defense-in-depth.md
│   ├── systematic-debugging/condition-based-waiting.md
│   ├── systematic-debugging/condition-based-waiting-example.ts
│   ├── systematic-debugging/find-polluter.sh
│   └── using-git-worktrees/SKILL.md
├── LICENSE
└── README.md
```

## Attribution

Skills adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills), pinned at commit `22f0b46`, then compressed to the marketplace's terse style. MIT License, Copyright (c) 2025 Jesse Vincent. See [LICENSE](LICENSE).
