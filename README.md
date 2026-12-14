# agent-accelerator

A [Claude Code](https://docs.claude.com/en/docs/claude-code) **plugin marketplace**.

A marketplace is a git repo with a `.claude-plugin/marketplace.json` manifest that lists
one or more plugins. Each plugin bundles slash commands, subagents, skills, hooks, and/or
MCP servers that users can install into Claude Code.

## Plugins

| Plugin | Description |
|--------|-------------|
| [`accelerator-core`](plugins/accelerator-core) | Core skills for remote work over SSH (`safe-ssh-exec`), credential lookup, terse replies, and Herdr routing. See the [plugin README](plugins/accelerator-core/README.md). |
| [`accelerator-dev`](plugins/accelerator-dev) | Developer workflow skills: kernel and hypervisor debugging, receiving code review, worktree isolation, Conventional Commits, and the `topcoder` general coding rules. See the [plugin README](plugins/accelerator-dev/README.md). |

## Install (for users)

```bash
# Add this marketplace
claude plugin marketplace add acefei/agent-accelerator

# Install a plugin
claude plugin install accelerator-core@agent-accelerator
claude plugin install accelerator-dev@agent-accelerator

# Verify
claude plugin list
```

Or use the `/plugin` command from inside Claude Code.

## Layout

```
agent-accelerator/
├── .github/workflows/
│   ├── validate.yml                # CI: skills-ref, plugin validate, SkillEvaluator gate + LLM report
│   └── skill-activation.yml         # Manual Tier 3 live-agent evaluation
├── .claude-plugin/
│   └── marketplace.json            # marketplace manifest (lists plugins)
└── plugins/
    ├── accelerator-core/           # core skills plugin
    │   ├── .claude-plugin/plugin.json
    │   ├── skills/                 # one dir per skill, with SKILL.md and optional evals/
    │   └── README.md
    └── accelerator-dev/            # developer workflow skills
        ├── .claude-plugin/plugin.json
        ├── skills/                 # one dir per skill, with SKILL.md and optional evals/
        ├── LICENSE                 # upstream MIT notice (obra/superpowers)
        └── README.md
```

A plugin may also contain `commands/` (slash commands), `agents/` (subagents), `hooks/`
(hooks), and a root `.mcp.json` (MCP servers).

## Shared workflow boundaries

- Worktree paths follow user instructions; otherwise use `<primary-checkout>/.git-worktree/<branch>`.
- Herdr opens that prepared checkout explicitly; isolation never auto-stashes changes or commits ignore rules.
- Remote writes and review replies need user confirmation; skill instructions do not grant approval.
- `topcoder` governs coding, `systematic-debugging` governs diagnosis, and `terse-reply` governs chat style without dropping required evidence.

## Add a new plugin

1. Copy an existing plugin dir, e.g. `cp -r plugins/accelerator-core plugins/<your-plugin>`.
2. Edit `plugins/<your-plugin>/.claude-plugin/plugin.json` (`name`, `description`, `version`).
3. Replace its `skills/` with your own.
4. Add an entry to the `plugins` array in `.claude-plugin/marketplace.json`.
5. Validate: `claude plugin validate plugins/<your-plugin>/.claude-plugin/plugin.json`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full contribution guide.

## Manifest gotchas

- `version` is effectively **required** for reliable validation.
- In `plugin.json`, `skills` and `commands` must be **arrays** (e.g. `["./skills/"]`).
- Do **not** declare `agents` or `hooks` in `plugin.json` — they are auto-discovered from
  the `agents/` directory and `hooks/hooks.json`. Declaring them triggers validation errors.
- A root `.mcp.json` is auto-discovered and will try to start its servers on install.
