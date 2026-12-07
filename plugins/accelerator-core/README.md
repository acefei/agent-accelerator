# accelerator-core

Core plugin for the **agent-accelerator** marketplace.

| Component | What it does |
|-----------|--------------|
| `remote-ssh-ops` (skill) | Safe remote work over SSH, security first: key-only auth with enforced options, strict host keys, no secrets in argv, login-shell scripts over stdin, checksum-guarded atomic file edits. |
| `secrets-cli` (skill) | Ask the store before asking you: look a credential up in the local `secrets` CLI (sops + age), inject it with `secrets exec` so it never reaches the transcript or `ps`, and only prompt you when the name is absent. |
| `git-worktree` (skill) | One worktree per task instead of a branch switch, with clean-up. |
| `talkischeap` (skill) | Terse replies: answer first, ceremony cut, every technical fact, code span, path, and error kept exact. Stays on until "stop talkischeap" or "normal mode". |

The `talkischeap` rules are adapted from [Caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman), rewritten for this marketplace.

## Install

```bash
claude marketplace add agent-accelerator acefei/agent-accelerator
claude plugin install accelerator-core@agent-accelerator
```

Restart Claude Code after install so the plugin loads.

## Layout

```
accelerator-core/
├── .claude-plugin/plugin.json
├── skills/
│   ├── git-worktree/SKILL.md
│   ├── remote-ssh-ops/SKILL.md
│   ├── secrets-cli/SKILL.md
│   └── talkischeap/SKILL.md
└── README.md
```
