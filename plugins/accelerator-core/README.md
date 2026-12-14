# accelerator-core

Core plugin for the **agent-accelerator** marketplace.

| Component | What it does |
|-----------|--------------|
| `herdr-router` (skill) | Route a Herdr request to the right product: `HERDR_ENV=1` means the herdr TUI (`herdr --skill`), `HC_TERMINAL_ID` means the desktop app (`herdr-app --skill` and `hc --skill`). Outside both, it checks what is running and asks when it is unclear. |
| `safe-ssh-exec` (skill) | Safe remote work over SSH, security first: key-only auth with enforced options, strict host keys, no secrets in argv, login-shell scripts over stdin, checksum-guarded atomic file edits. |
| `secrets-cli` (skill) | Ask the store before asking you: look a credential up in the local `secrets` CLI (sops + age), inject it with `secrets exec` so it never reaches the transcript or `ps`, and only prompt you when the name is absent. |
| `terse-reply` (skill) | Terse replies: answer first, cut ceremony, keep technical facts exact, print URLs so Ghostty makes them clickable. Stays on until disabled in the agent config. |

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

## Tests

PR changes inside any of these four skill directories run SkillEvaluator Tier 1, which gates, plus an advisory
Tier 3 run that reports whether the agent actually opened `SKILL.md` (`skill_activation`). Each skill's reviewed
case lives in `evals/evals.json` and asks for guidance, so no remote host or Herdr binary is needed. See
[the contribution guide](../../CONTRIBUTING.md#automatic-skill-validation) for details.
