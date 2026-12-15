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
│   └── validate.yml                # CI: Tier 1 gate + SkillEvaluator activation check
├── .claude-plugin/
│   └── marketplace.json            # marketplace manifest (lists plugins)
└── plugins/
    ├── accelerator-core/           # core skills plugin
    │   ├── .claude-plugin/plugin.json
    │   ├── skills/                 # one dir per skill, each with SKILL.md
    │   └── README.md
    └── accelerator-dev/            # developer workflow skills
        ├── .claude-plugin/plugin.json
        ├── skills/                 # one dir per skill, each with SKILL.md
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

## Skill tests

The single `skill validation` workflow runs on PR changes under plugin `skills/` folders. It reads the PR diff to
find changed skills, so no skill names appear in the workflow.

- **Tier 1** runs `skillevaluator tier1 --no-llm`. Static and deterministic, about five seconds per skill, and it
  gates the job.
- **Activation** runs SkillEvaluator Tier 3 (`--tiers 1,3 --autopilot`, OpenCode in Docker, one case and one
  attempt per arm) and reports `tier3.skill_activation.status` per skill: `activated` when the agent opened
  `SKILL.md`, `never_activated` when it answered without reading it. Advisory, so it never fails the job.

Cases live in each skill's `evals/evals.json` and ask for guidance rather than execution, so no SSH host or Herdr
binary is needed. See [CONTRIBUTING.md](CONTRIBUTING.md#automatic-skill-validation) for details.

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
