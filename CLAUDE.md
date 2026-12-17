# agent-accelerator

Claude Code plugin marketplace. Plugins live in `plugins/<plugin>/` and ship skills, agents, commands, hooks, and MCP servers.

Create or change a skill with the `skill-creator` skill, then apply the rules below.

## Keep docs in sync

Add, rename, remove, or materially change a component (skill, agent, command, hook, MCP server, plugin)? Update its docs in the same commit. Code without docs, or docs without code, is a bug.

1. Root `README.md`: Plugins table, install commands.
2. `plugins/<plugin>/README.md`: skill table.
3. `SKILL.md` `description`: accurate and trigger-oriented.
4. `.claude-plugin/marketplace.json`: entry matches the plugin's `plugin.json`.
5. Versions: bump `version` in `plugin.json` and its marketplace entry, and `metadata.version` in the marketplace. Patch by default, minor for a user-visible feature, major for a breaking change.
6. Run `claude plugin validate .` locally; it must pass. See [Validate](#validate) for SkillEvaluator checks.

Scripts are payload for a skill, command, or hook. They get no README row.

## Terse metadata

Applies to `description`, `argument-hint`, and other metadata loaded every session.

- Say what it does and when to use it, in one or two short sentences. Cut filler, background, how-it-works, and examples; detail belongs in the body.
- Keep every trigger that makes Claude invoke it correctly (task types, domain terms, user phrases). Test: from the description alone, would Claude load it for the right tasks and not near misses? A cut that loses a trigger goes back in.
- Add "Skip when ..." only if the skill would misfire on neighboring tasks.

## Manifest rules

Wrong values cause install or validation errors.

- `version` is required in `plugin.json` and in each marketplace entry. `name` matches the directory and the marketplace entry.
- In `plugin.json`, `skills` and `commands` are arrays (`"skills": ["./skills/"]`). Never declare `agents` or `hooks`; they are auto-discovered.
- A root `.mcp.json` auto-starts its servers on install; ship it as `.mcp.json.example` to keep it inactive.
- Use `${ENV_VAR}` for secrets and `${CLAUDE_PLUGIN_ROOT}` for bundled paths. No literal secrets or absolute paths.
- External plugin: `"source": {"source": "url", "url": "<repo>.git", "sha": "<commit>"}` (`git-subdir` plus `path` for a subfolder; `"strict": false` plus `"skills"` for a bare skills folder). Set `version` to upstream's at that sha; update `sha` and `version` together.

## Validate

- `claude plugin validate .`, and `uvx --from skillevaluator==1.4.0 skillevaluator tier1 plugins/<plugin>/skills/<skill> --no-llm` per changed skill.
- PRs (`validate.yml`), including forks, gate only on Tier 1 without an LLM, for each skill with any added, modified or deleted file under `plugins/*/skills/<skill>/`. Skills the PR removes are skipped.
- On Mondays at 02:17 UTC, `weekly.yml` runs Tier 2 deduplication and Tier 3 live evaluations on all default-branch skills with `NVIDIA_API_KEY`. Tier 3 runs one case per skill with OpenCode in Docker. Failed checks or failed with-skill cases fail the weekly run, not PRs. Activation is reported separately.
- Let `--autopilot` generate a starter case on the runner. Do not commit generated cases. Only add a curated `evals/evals.json` for a repeatable regression test. Keep it answer-only so it does not require tools missing from Docker.
- Tier 3 model forms: `--agent-model opencode=nvidia/nvidia/nemotron-3-ultra-550b-a55b`, `SKILL_EVAL_LLM_MODEL=nvidia/nemotron-3-ultra-550b-a55b`.
