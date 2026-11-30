# agent-accelerator

A [Claude Code](https://docs.claude.com/en/docs/claude-code) **plugin marketplace**.

A marketplace is a git repo with a `.claude-plugin/marketplace.json` manifest that lists
one or more plugins. Each plugin bundles slash commands, subagents, skills, hooks, and/or
MCP servers that users can install into Claude Code.

## Plugins

| Plugin | Provides | Description |
|--------|----------|-------------|
| [`accelerator-core`](plugins/accelerator-core) | `/speak-aloud` command + `remote-ssh-ops`, `secrets-cli` and `git-worktree` skills | Read Claude's replies aloud via TTS (toggleable, incl. Docker→host bridge), a security-first primitive for remote work over SSH (key-only, strict host keys, guarded edits), and credential lookup from the local sops+age store before Claude asks you for a token, and a worktree per task (parallel work, long builds, experiments, multi-repo) with a clean-up lifecycle. |
| [`accelerator-loops`](plugins/accelerator-loops) | `/setup-loops` + `/loop-create` `/loop-run` `/loop-status` `/loop-stop` `/loop-remove` commands | Claude Loops: scaffold a `claude-loops/` workspace and drive repeatable, verified workflows via slash commands. `loop-create` interviews you step by step and writes a fully-filled loop. |
| [`simple-english`](https://github.com/AminBlg/SimpleEnglish) | `simple-english` skill + output style | External, re-published at a pinned commit. Write technical text in ASD-STE100 Simplified Technical English. |
| [`mattpocock-skills`](https://github.com/mattpocock/skills) | grilling, spec/ticket, TDD, code-review and domain-modelling skills | External, re-published at a pinned commit. Matt Pocock's engineering skills. |
| [`gh-skills`](https://github.com/cli/cli/tree/trunk/skills) | `gh` and `gh-skill` skills | External, re-published at a pinned commit (a skills folder without a plugin manifest, so `strict: false`). GitHub CLI usage for agents. |
| [`tokeneconomizer`](https://github.com/microsoft/TokenEconomizer) | hooks + slash commands | External, re-published at a pinned commit. Learns per repository to cut token cost: micro-skills, tool pruning, failure-loop guard. Needs Python 3.10+. |

## Install (for users)

```bash
# Add this marketplace
claude marketplace add agent-accelerator acefei/agent-accelerator

# Install a plugin
claude plugin install accelerator-core@agent-accelerator
claude plugin install accelerator-loops@agent-accelerator
claude plugin install simple-english@agent-accelerator
claude plugin install mattpocock-skills@agent-accelerator
claude plugin install gh-skills@agent-accelerator
claude plugin install tokeneconomizer@agent-accelerator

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
    ├── accelerator-core/           # a plugin (bundles multiple skills)
    │   ├── .claude-plugin/
    │   │   └── plugin.json         # plugin manifest
    │   ├── hooks/hooks.json        # hooks (auto-discovered)
    │   ├── scripts/                # files referenced via ${CLAUDE_PLUGIN_ROOT}
    │   ├── skills/                 # one dir per skill, each with SKILL.md
    │   └── README.md
    └── accelerator-loops/          # Claude Loops plugin
        ├── .claude-plugin/plugin.json
        ├── commands/               # setup-loops, loop-create/run/status/stop/remove
        ├── templates/              # bundled scaffolding (${CLAUDE_PLUGIN_ROOT})
        └── README.md
```

A plugin may also contain `commands/` (slash commands), `agents/` (subagents), and a root
`.mcp.json` (MCP servers).

## Add a new plugin

1. Copy an existing plugin dir, e.g. `cp -r plugins/accelerator-core plugins/<your-plugin>`.
2. Edit `plugins/<your-plugin>/.claude-plugin/plugin.json` (`name`, `description`, `version`).
3. Replace its skills/hooks/scripts with your own.
4. Add an entry to the `plugins` array in `.claude-plugin/marketplace.json`.
5. Validate: `claude plugin validate plugins/<your-plugin>/.claude-plugin/plugin.json`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full contribution guide.

## Manifest gotchas

- `version` is effectively **required** for reliable validation.
- In `plugin.json`, `skills` and `commands` must be **arrays** (e.g. `["./skills/"]`).
- Do **not** declare `agents` or `hooks` in `plugin.json` — they are auto-discovered from
  the `agents/` directory and `hooks/hooks.json`. Declaring them triggers validation errors.
- A root `.mcp.json` is auto-discovered and will try to start its servers on install.
