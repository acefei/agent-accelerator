# Contributing to agent-accelerator

This repo is a **Claude Code plugin marketplace**. Each plugin lives under `plugins/<name>/`
and is listed in `.claude-plugin/marketplace.json`. This guide explains how to add or change
a plugin.

## Repository layout

```
agent-accelerator/
├── .claude-plugin/
│   └── marketplace.json        # marketplace manifest — lists every plugin
├── plugins/
│   └── <plugin>/
│       ├── .claude-plugin/
│       │   └── plugin.json     # plugin manifest
│       ├── commands/           # slash commands        (*.md)        — optional
│       ├── agents/             # subagents             (*.md)        — optional, auto-discovered
│       ├── skills/<skill>/SKILL.md   # skills                        — optional, auto-discovered
│       ├── hooks/hooks.json    # hooks                                — optional, auto-discovered
│       ├── scripts/            # files referenced via ${CLAUDE_PLUGIN_ROOT}
│       ├── .mcp.json           # MCP servers                          — optional, auto-discovered
│       └── README.md
├── README.md
└── CONTRIBUTING.md
```

## Add a new plugin

1. **Scaffold** by copying an existing plugin:
   ```bash
   cp -r plugins/accelerator-core plugins/<your-plugin>
   ```
2. **Edit the plugin manifest** `plugins/<your-plugin>/.claude-plugin/plugin.json`:
   set `name` (must match the directory), `description`, and `version`.
3. **Replace the components** (commands / agents / skills / hooks / scripts) with your own.
4. **Register it** in `.claude-plugin/marketplace.json` by adding an entry to `plugins`
   with `name`, `description`, `source` (`./plugins/<your-plugin>`), `version`, and
   `author`.
5. **Validate and test** (below), then open a PR.

## Manifest rules (validation gotchas)

These come from real validator behavior — getting them wrong causes install/validation errors:

- `version` is effectively **required** in both `plugin.json` and each marketplace entry.
- In `plugin.json`, `skills` and `commands` must be **arrays**, even for one entry:
  `"skills": ["./skills/"]`.
- Do **not** declare `agents` or `hooks` in `plugin.json`. They are auto-discovered from
  the `agents/` directory and `hooks/hooks.json`; declaring them triggers errors.
- A root `.mcp.json` is auto-discovered and its servers start on install. Ship it as
  `.mcp.json.example` if you don't want it active by default.
- The plugin's `name` must match its directory name and its marketplace entry `name`.

## Component conventions

| Component | Path | Notes |
|-----------|------|-------|
| Command | `commands/<name>.md` | Frontmatter: `description`, optional `argument-hint`. Invoked as `/<name>`. |
| Agent | `agents/<name>.md` | Frontmatter: `name`, `description`, `tools` (array), `model`. Auto-discovered. |
| Skill | `skills/<name>/SKILL.md` | Frontmatter: `name`, `description`. The `description` decides when Claude uses it — make it trigger-oriented. |
| Hook | `hooks/hooks.json` | Standard Claude Code hooks schema. Auto-loaded. |
| MCP | `.mcp.json` | `{ "mcpServers": { ... } }`. Auto-discovered. |

### `${CLAUDE_PLUGIN_ROOT}`

The harness sets this to the plugin's installed directory. Reference bundled scripts and
assets relative to it — e.g. a hook command of
`${CLAUDE_PLUGIN_ROOT}/scripts/foo.sh`. Never hard-code absolute paths.

## Re-publish an external plugin

A plugin that lives in another repo is listed with a `url` source and a pinned `sha`, so
that one marketplace installs everything:

```json
"source": { "source": "url", "url": "https://github.com/<owner>/<repo>.git", "sha": "<commit>" }
```

The upstream repo must have `.claude-plugin/plugin.json` at its root. For a plugin in a
subfolder, use `"source": "git-subdir"` with a `path`. For a plain skills folder with no
`plugin.json`, also set `"strict": false` and list the skill folders in `"skills"`, as a
`git-subdir` entry with an explicit skills list does. Set the entry
`version` to the `version` in that file at the pinned commit. To update, change `sha` and
`version` together, then bump `metadata.version`.

## Validate and test

```bash
# Validate JSON manifests
python3 -c "import json; json.load(open('.claude-plugin/marketplace.json'))"
python3 -c "import json; json.load(open('plugins/<your-plugin>/.claude-plugin/plugin.json'))"

# If the Claude CLI is available:
claude plugin validate plugins/<your-plugin>/.claude-plugin/plugin.json

# Lint any scripts you add
bash -n plugins/<your-plugin>/scripts/*.sh
python3 -m py_compile plugins/<your-plugin>/scripts/*.py

# Run native Tier 1 validation (Python 3.12+)
uvx --from skillevaluator==1.4.0 skillevaluator tier1 plugins/<your-plugin>/skills/<skill> --no-llm

# Run the live activation check (Docker and NVIDIA_API_KEY)
uvx --from 'skillevaluator[tier3]==1.4.0' skillevaluator validate plugins/<your-plugin>/skills/<skill> \
  --tiers 1,3 --autopilot --agents opencode --env-mode docker \
  --n-attempts 1 --n-concurrent 1 --max-cases 1 \
  --agent-model opencode=nvidia/nvidia/nemotron-3-ultra-550b-a55b

# Lint the workflow
actionlint .github/workflows/validate.yml
```

### Automatic skill validation

The single `skill validation` workflow runs on PRs touching `plugins/*/skills/**`. One step reads the PR diff to
build the list of changed skills, so no skill names appear in the workflow and a new skill is picked up with no
edit. Unselected changes run nothing.

**Tier 1 gates.** `skillevaluator tier1 --no-llm` runs schema, security, PII, license, quality, script lint, and
harness checks. It is static and deterministic, takes about five seconds per skill, and needs no Docker or API
key.

**Activation is measured by SkillEvaluator, not by a proxy.** Tier 3 runs a real agent in Docker
(`--tiers 1,3 --autopilot`, one case and one attempt per arm) and reports `tier3.skill_activation.status`:
`activated` when the agent opened `SKILL.md`, `never_activated` when it answered without reading it. The job
summary prints that status per changed skill. A catalog-selection test would only show which skill the model
*claims* it would load, which is a different question.

Tier 3 is advisory and never fails the job; a miss or an unscoreable run is reported and the build stays green.
Each selected skill ships one reviewed case in `evals/evals.json`. `--autopilot` reuses it unchanged and
generates a starter only when the file is missing.

Keep cases answer-only: a case that asks the agent to run `herdr`, `ssh` or `gh` makes the tool demand those
binaries in the image, and the run is then discarded as "environment invalid" before activation can be observed.
Declare real packages in `scripts/apt-packages.txt`, or copy stubs in `evals/environment/Dockerfile`, only when a
case truly has to execute something.

The skill model needs two forms: `--agent-model` takes the full catalog id,
`opencode=nvidia/nvidia/nemotron-3-ultra-550b-a55b`, while `SKILL_EVAL_LLM_MODEL` takes the native provider name,
`nvidia/nemotron-3-ultra-550b-a55b`. Dropping the doubled prefix makes the tool skip Tier 3 with "requires a full
NVIDIA Build catalog model ID". Tier 3 needs the `NVIDIA_API_KEY` repo secret, so fork PRs are skipped.

Plugin marketplace validation remains a local check.

Then install locally and exercise the plugin:

```bash
claude plugin marketplace add acefei/agent-accelerator
claude plugin install <your-plugin>@agent-accelerator
```

## Commit & PR conventions

- Use **Conventional Commits**: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`.
  Example: `feat(accelerator-core): add a new skill`.
- Keep each plugin's changes in focused commits.
- In the PR description, say what the plugin does and how you tested it (commands run,
  environments covered).
- Do not commit secrets, credentials, or machine-specific paths. `__pycache__/`, `*.pyc`,
  and `*.tgz` are git-ignored.
