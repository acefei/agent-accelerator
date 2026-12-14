# accelerator-core

Core plugin for the **agent-accelerator** marketplace.

| Component | What it does |
|-----------|--------------|
| `herdr-router` (skill) | Detect TUI or desktop and read its installed manual; open the task's prepared worktree explicitly without changing the original checkout or bypassing approval. |
| `safe-ssh-exec` (skill) | Key-only SSH, strict host keys, no secrets in argv, login-shell scripts over stdin, checksum-guarded edits, and confirmation before each remote write. |
| `secrets-cli` (skill) | Ask the store before asking you: look a credential up in the local `secrets` CLI (sops + age), inject it with `secrets exec` so it never reaches the transcript or `ps`, and only prompt you when the name is absent. |
| `terse-reply` (skill) | Guide every reply once loaded: answer first, cut ceremony, preserve technical facts and clickable URLs; activation still depends on the agent. |

## Install

```bash
claude plugin marketplace add acefei/agent-accelerator
claude plugin install accelerator-core@agent-accelerator
```

Restart Claude Code after install so the plugin loads.

## Layout

```
accelerator-core/
├── .claude-plugin/plugin.json
├── skills/
│   ├── herdr-router/SKILL.md
│   ├── safe-ssh-exec/SKILL.md
│   ├── secrets-cli/SKILL.md
│   └── terse-reply/SKILL.md
└── README.md
```
