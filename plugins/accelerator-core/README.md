# accelerator-core

Core plugin for the **agent-accelerator** marketplace.

| Component | What it does |
|-----------|--------------|
| `/speak-aloud` (command) | Read Claude's replies aloud via TTS, incl. Docker→host bridge. Off by default. |
| `remote-ssh-ops` (skill) | Safe remote work over SSH, security first. |
| `secrets-cli` (skill) | Look a credential up in the local `secrets` store before asking you. |
| `git-worktree` (skill) | One worktree per task instead of a branch switch, with clean-up. |

Each skill's `SKILL.md` and `/speak-aloud check` are the reference.

## Install

```bash
claude marketplace add agent-accelerator acefei/agent-accelerator
claude plugin install accelerator-core@agent-accelerator
```

Then restart Claude Code once so the hooks load, and run `/speak-aloud on` to enable speech.
