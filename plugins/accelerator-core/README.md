# accelerator-core

Core plugin for the **agent-accelerator** marketplace.

| Component | What it does |
|-----------|--------------|
| `herdr-router` (skill) | Detect Herdr TUI or desktop app and read its installed manual. |
| `safe-ssh-exec` (skill) | Run remote commands and edits over SSH with key-only auth, strict host keys and checksum-guarded edits. |
| `secrets-cli` (skill) | Look credentials up in the local `secrets` CLI before asking the user; inject with `secrets exec`. |
| `terse-reply` (skill) | Answer first, cut ceremony, keep technical facts exact. |

## Install

```bash
claude plugin marketplace add acefei/agent-accelerator
claude plugin install accelerator-core@agent-accelerator
```

Restart Claude Code after install so the plugin loads.

## Tests

See [CLAUDE.md](../../CLAUDE.md#validate).
