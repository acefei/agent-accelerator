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

# Validate a Tier 3 dataset without calling a model (Python 3.12+)
uvx --from 'skillevaluator[tier3]==1.4.0' skillevaluator tier3 validate plugins/<your-plugin>/skills/<skill> --strict

# Check CI selection and result handling without NVIDIA requests
python3 -m unittest discover -s .github/scripts -p 'test_*.py'
actionlint .github/workflows/skill-activation.yml
```

### Automatic Tier 3 tests

There is one GitHub Actions workflow: `skill activation`. It runs on PRs touching
`plugins/*/skills/**`, with no manual, scheduled, or push-to-main trigger. It tests only changed skills in
the selected set: `herdr-router`, `remote-ssh-ops`, `secrets-cli`, `terse-reply`, and `topcoder`.
Unselected skills and PRs with no selected skill changes make no NVIDIA requests. Fork PRs are skipped because
they do not receive the repository's API key.

Selection uses the PR merge-base diff, including changes to nested references and evaluation files. Deleted
skills are skipped; deleting a file inside a surviving selected skill still tests that skill. Each subsequent
PR update can rerun its affected skills. Merging the PR does not spend requests again.

SkillEvaluator 1.4.0 runs one positive smoke case and one attempt per arm, with and without the skill, using
OpenCode in isolated Docker containers and NVIDIA Build's `nvidia/nemotron-3-ultra-550b-a55b`. Skills run
sequentially, and a shared concurrency group prevents overlapping workflow runs in this repository. Other
repositories sharing `NVIDIA_API_KEY` can still consume its quota.

The job fails on invalid datasets, execution or judge errors, a skill that did not activate, or a failed
with-skill task. The baseline must complete but is allowed to fail its task. A failure does not stop the
remaining selected skills. The job summary and `skill-activation-*` artifact retain each result, including
the HTML report and agent trajectories.

The first case in each skill's `evals/evals.json` is the smoke case. These one-case tests confirm a narrow
activation/behavior example; they do not establish broad quality or false-trigger rates. Keep the prompts
and assertions about user-visible outcomes, and put the target skill in `expected_skill` instead of grading
skill loading as a task assertion. The SSH and credential cases use captured examples, not real hosts or
credentials.

To cover another owned skill, add its path to `SELECTED_SKILLS` in `.github/scripts/tier3.py`, add a reviewed
`evals/evals.json`, and update the plugin README. CI intentionally runs no Tier 1, Tier 2, schema, or plugin
validation jobs; keep the local checks above before opening a PR.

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
