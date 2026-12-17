# agent-accelerator

A [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin marketplace.

## Plugins

| Plugin | Description |
|--------|-------------|
| [`accelerator-core`](plugins/accelerator-core) | Skills for SSH remote work (`safe-ssh-exec`), credential lookup (`secrets-cli`), Herdr routing (`herdr-router`), and terse replies (`terse-reply`). See the [plugin README](plugins/accelerator-core/README.md). |
| [`accelerator-dev`](plugins/accelerator-dev) | Skills `flame-mantra`, `gh-review-artifact`, `receiving-code-review`, `systematic-debugging`, and `topcoder`. See the [plugin README](plugins/accelerator-dev/README.md). |

Precedence: `topcoder` governs coding, `flame-mantra` governs refactoring and deletion, `systematic-debugging` governs diagnosis, and `terse-reply` governs chat style without dropping required evidence.

## Install

```bash
claude plugin marketplace add acefei/agent-accelerator
claude plugin install accelerator-core@agent-accelerator
claude plugin install accelerator-dev@agent-accelerator
claude plugin list
```

Or use `/plugin` inside Claude Code.

Contributing: see [CLAUDE.md](CLAUDE.md).
