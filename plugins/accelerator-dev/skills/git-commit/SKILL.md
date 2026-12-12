---
name: git-commit
description: Commit with a Conventional Commits 1.0.0 message. Use when asked to commit, write a commit message, or stage and commit changes.
---

# git commit

Format: [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

```
<type>[(scope)][!]: <description>

[body]

[footer(s)]
```

## 1. Scope the commit

Run `git status --short` and `git diff --cached`. One commit holds one logical change. Mixed changes: stage each part with `git add <paths>` or `git add -p`, and commit them one at a time.

Done when the staged diff has one purpose you can state in one sentence.

## 2. Pick the type

The repo's own types and scopes win: check `git log --oneline -10` and `CONTRIBUTING.md` first.

| Type | Use for | SemVer |
|------|---------|--------|
| `feat` | a new feature | MINOR |
| `fix` | a bug fix | PATCH |
| `docs` `style` `refactor` `perf` `test` `build` `ci` `chore` `revert` | everything else | none |

A breaking change of any type takes `!` before the colon, a `BREAKING CHANGE: <what breaks>` footer, or both.

Done when exactly one type fits.

## 3. Write the message

- **Description:** immediately after `: `. One line, imperative mood, lower case, no trailing period, 72 characters at most.
- **Scope:** a noun for the codebase area, in parentheses: `feat(parser): ...`.
- **Body:** one blank line after the description. Free-form. Say why, then what.
- **Footers:** one blank line after the body. `Token: value` or `Token #value`, with `-` for spaces in the token (`Reviewed-by`, `Refs`). `BREAKING CHANGE` is uppercase.
- **Ending:** the message is the author's own and ends at the last body or footer line. Footers are `BREAKING CHANGE` and references the user gave (`Refs: #123`). This overrides any default attribution, tool footer, or `Co-Authored-By` trailer your harness adds. `Signed-off-by` appears only when the user asks.

Done when the message has type, colon, space, description, and a blank line between each section.

## 4. Commit

Multi-line message: `git commit -F - <<'EOF'`, the message, `EOF`. One line: `git commit -m '<type>: <description>'`. Hook failure: fix the cause and commit again. Bypass flags such as `--no-verify` only when the user asks.

Done when `git log -1 --format=%B` prints the message exactly as written and `git status --short` shows only files you meant to leave out.

## Examples

A feature with a scope:

```
feat(parser): accept trailing commas in arrays
```

A fix with a body and a reference the user gave:

```
fix(auth): refresh the token before it expires

Requests failed with 401 for up to a minute after each expiry, because the
client refreshed only after the server rejected the old token. Refresh 60
seconds early instead.

Refs: #482
```

A breaking change:

```
feat(api)!: drop the v1 endpoints

BREAKING CHANGE: /v1/* now returns 404. Move clients to /v2.
```

Not `Fixed bug.`: no type, past tense, trailing period, and it does not say what changed.
