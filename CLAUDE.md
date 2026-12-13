# agent-accelerator

Claude Code plugin marketplace. Plugins live in `plugins/<plugin>/` and ship skills, agents, commands, hooks, and MCP servers. How to add a component: `CONTRIBUTING.md`.

## Keep docs in sync

Add, rename, remove, or materially change a component (skill, agent, command, hook, MCP server, plugin)? Update its docs in the same commit. Code without docs, or docs without code, is a bug.

1. Root `README.md`: Plugins table, Layout tree, install commands.
2. `plugins/<plugin>/README.md`: skill table and layout.
3. `SKILL.md` `description`: accurate and trigger-oriented.
4. `.claude-plugin/marketplace.json`: entry matches the plugin's `plugin.json`.
5. Versions: bump `version` in `plugin.json` and its marketplace entry, and `metadata.version` in the marketplace. Patch by default, minor for a user-visible feature, major for a breaking change.
6. Run `claude plugin validate .` locally. CI runs SkillEvaluator Tiers 1 and 3 for selected skills.

Scripts are payload for a skill, command, or hook. They get no README row.

## Terse metadata

Applies to `description`, `argument-hint`, and any other metadata that loads into context for every session.

- Say what it does and when to use it. One or two short sentences.
- Keep every trigger that makes Claude invoke it correctly: task types, domain terms, phrases users say.
- Cut filler, background, how-it-works, and examples. Detail belongs in the body.
- Add "Skip when ..." only if the skill would misfire on neighboring tasks.
- Test: from the description alone, would Claude load it for the right tasks and not for near misses? A cut that loses a trigger goes back in.

## Manifest rules

- `version` is required in `plugin.json` and in each marketplace entry.
- `skills` and `commands` in `plugin.json` are arrays, or omit them and rely on auto-discovery.
- Never declare `agents` or `hooks` in `plugin.json`. Both are auto-discovered.
- Reference bundled files with `${CLAUDE_PLUGIN_ROOT}`, never absolute paths.
- Never commit secrets. Use `${ENV_VAR}` in `.mcp.json` and hooks.

## Done when

- [ ] Component files follow `CONTRIBUTING.md`.
- [ ] READMEs and marketplace entry match the code.
- [ ] Versions bumped.
- [ ] `claude plugin validate .` passes.
