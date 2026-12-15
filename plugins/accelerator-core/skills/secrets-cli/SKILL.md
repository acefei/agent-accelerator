---
name: secrets-cli
description: Look up credentials in the local `secrets` CLI (sops + age) before asking the user. Use when a task needs a token, password, API key, or login; on 401/403 or a missing `.env` value; or to store, list, search, or inject a secret. Inject with `secrets exec`.
---

# Secrets CLI

> **Ask the store first. Ask the user last.**

## Phase 0 - Check the store

```bash
command -v secrets            # not found -> see "If the CLI is missing"
secrets list                  # one name per line; non-zero if key/store missing
```

`secrets list` failing means no store or no key, not "no secrets". Report which.

## Phase 1 - Find the name

Names are env-var style (`GITHUB_TOKEN`). Search before concluding a credential is absent:

```bash
secrets search 'jira|atlassian'    # regex over NAMES only, case-insensitive
```

Try aliases (`GH_TOKEN` vs `GITHUB_TOKEN`) first.

## Phase 2 - Use the value without exposing it

| Situation | Command |
|---|---|
| Run one command that reads env vars (default) | `secrets exec -- <cmd> <args>` |
| Same, hide the rest of your environment | `secrets exec --pristine -- <cmd>` |
| Load a named subset into this shell | `source <(secrets export --file names.txt)` |
| Feed one value on stdin | `secrets get NAME \| <cmd> --token-stdin` |

Never let a value reach the transcript, argv or a file, even once:

```bash
echo "$(secrets get TOKEN)"                                # prints into the transcript
curl -H "Authorization: Bearer $(secrets get TOKEN)" ...   # visible in ps and history
secrets get TOKEN > /tmp/token                             # plaintext on disk
```

See `secrets --help` and `secrets exec --help`. Commands: `init list get set delete search export exec`.

## Phase 3 - Only now, ask the user

If the name is absent, say what is missing and what it is for. The user runs `secrets set NAME` themselves
(hidden prompt), then continue with Phase 2. Never ask them to paste the value. If they paste one anyway, use it,
say it is now in the transcript, and suggest they rotate it.

## If the CLI is missing

Say it is missing; the user installs it (`utility/secrets` in [dotfiles-mise](https://github.com/acefei/dotfiles-mise); needs `sops`, `age`, `jq`, which `mise` supplies). No plaintext fallback.

## Never

- Print, log or write a secret value, or pass one as a command-line argument. Never print the key.
- Read the age key (`$SOPS_AGE_KEY_FILE`).
- Commit the store (`$SECRETS_FILE`, encrypted, default in `~/.config/mise/`) or the key (`$SOPS_AGE_KEY_FILE`, default `~/.config/mise/age.txt`) without checking which one you have.
