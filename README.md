# agent-accelerator

A [Claude Code](https://docs.claude.com/en/docs/claude-code) **plugin marketplace**.

A marketplace is a git repo with a `.claude-plugin/marketplace.json` manifest that lists
one or more plugins. Each plugin bundles slash commands, subagents, skills, hooks, and/or
MCP servers that users can install into Claude Code.

## Plugins

| Plugin | Description |
|--------|-------------|
| [`accelerator-core`](plugins/accelerator-core) | Core skills for remote work over SSH, credential lookup, and terse replies. See the [plugin README](plugins/accelerator-core/README.md). |
| [`accelerator-loops`](plugins/accelerator-loops) | Claude Loops: scaffold a `claude-loops/` workspace and drive repeatable, verified workflows via slash commands. See the [plugin README](plugins/accelerator-loops/README.md). |
| [`accelerator-dev`](plugins/accelerator-dev) | Developer workflow skills: kernel and hypervisor debugging, requesting and receiving code review, worktree isolation, and the `topcoder` general coding rules. See the [plugin README](plugins/accelerator-dev/README.md). |

## Install (for users)

```bash
# Add this marketplace
claude plugin marketplace add acefei/agent-accelerator

# Install a plugin
claude plugin install accelerator-core@agent-accelerator
claude plugin install accelerator-loops@agent-accelerator
claude plugin install accelerator-dev@agent-accelerator

# Verify
claude plugin list
```

Or use the `/plugin` command from inside Claude Code.

## Layout

```
agent-accelerator/
├── .github/workflows/
│   └── validate.yml                # CI: skills-ref spec check + claude plugin validate
├── .claude-plugin/
│   └── marketplace.json            # marketplace manifest (lists plugins)
└── plugins/
    ├── accelerator-core/           # core skills plugin
    │   ├── .claude-plugin/plugin.json
    │   ├── skills/                 # one dir per skill, each with SKILL.md
    │   └── README.md
    ├── accelerator-dev/            # developer workflow skills
    │   ├── .claude-plugin/plugin.json
    │   ├── skills/                 # one dir per skill, each with SKILL.md
    │   ├── LICENSE                 # upstream MIT notice (obra/superpowers)
    │   └── README.md
    └── accelerator-loops/          # Claude Loops plugin
        ├── .claude-plugin/plugin.json
        ├── commands/               # setup-loops, loop-create/run/status/stop/remove
        ├── templates/              # bundled scaffolding (${CLAUDE_PLUGIN_ROOT})
        └── README.md
```

A plugin may also contain `commands/` (slash commands), `agents/` (subagents), `hooks/`
(hooks), and a root `.mcp.json` (MCP servers).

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
