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

# NVIDIA SkillEvaluator Tier 1 checks for one skill, as the CI gate runs them (Python 3.12+).
uvx --from skillevaluator==1.4.0 skillevaluator tier1 plugins/<your-plugin>/skills/<skill> --no-llm

# The same with the LLM checks CI reports, using an NVIDIA API key
NVIDIA_API_KEY=... SKILL_EVAL_LLM_PROVIDER=nv_build SKILL_EVAL_LLM_MODEL=nvidia/nemotron-3-ultra-550b-a55b \
  uvx --from 'skillevaluator[llm]==1.4.0' skillevaluator tier1 plugins/<your-plugin>/skills/<skill> --llm
```

CI runs SkillEvaluator Tier 1 in two jobs. Each scans only the skills a PR changes (any file under a skill's
folder); a push to `main` or a manual run (Actions, `validate`, Run workflow) scans every skill. A PR that changes
only CI files scans no skill, so a new SkillEvaluator pin is first exercised on all skills by the push to `main`.

- `skill-gate` is the quality gate. It runs static checks only, so its verdict is the same on every run. On a PR,
  any failing changed skill fails the check. On a push it only reports.
- `skill-llm-report` adds LLM checks (SkillSpector LLM security, verification and a rubric) through NVIDIA's API,
  with the `NVIDIA_API_KEY` repo secret and `nemotron-3-ultra-550b-a55b`. Their scores vary between runs, so this
  job only reports, in the run summary and the `skill-evaluator-llm-*` artifact. PRs from forks get no secrets and
  run without them. SkillEvaluator's default NVIDIA model, `nemotron-3.5-lightning-30b-a3b`, truncates its
  replies and leaves the scan incomplete, so keep the override.
  NVIDIA's free tier answers HTTP 429 once the key's quota is spent, and a 429 fails the job. To spend less, the
  job runs on PRs and manual runs only, not on a push to `main`; one run at a time across the repo; and one skill
  at a time. For an LLM pass over every skill, run the workflow by hand.

An incomplete scan fails either job. SkillSpector cannot finish a skill whose code builds a command at run time,
such as `eval "$(...)"`, so prefer a fixed command. Local results can differ from CI, which uses the pinned image
with every scanner installed.

### Live skill activation (manual)

Tier 1's Harness Check verifies that an agent can load a skill; it does not run an agent. To test activation and
behavior, use **Actions → skill activation → Run workflow** and select one of the five skills in the input. The
Tier 3 job runs the selected skill's one reviewed case with and without that skill, using OpenCode on NVIDIA
Build in Docker, one attempt, and one skill per run. The report shows whether the skill activated. It is advisory
and never blocks a PR. Runs share a concurrency group with `skill-llm-report`, so the NVIDIA API jobs do not
overlap.

Each run makes paid model calls to execute the two arms and grade the result. Dispatch only when you want a live
evaluation; inspect the retained Tier 3 report artifact for whether the skill activated and how each arm performed.
These one-case fixtures are smoke tests, not representative quality evidence; validation reports their coverage
gap. Add and review more cases, including non-trigger cases, before using Tier 3 for broader quality claims.
Edit a skill's `evals/evals.json` alongside its instructions when its target task or expected behavior changes.
Validate a dataset locally with:

```bash
uvx --from 'skillevaluator[tier3]==1.4.0' skillevaluator tier3 validate plugins/<plugin>/skills/<skill>
```

A SkillSpector finding on a line that only forbids or documents an action is still a finding. Reword the line
until the static scan passes; do not work around the gate. For example, write "never skip hooks" instead of
naming `--no-verify`, and name a credential file's directory instead of the file.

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
