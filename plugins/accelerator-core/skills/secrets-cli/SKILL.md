---
name: secrets-cli
description: Use when a token, password, API key, login or `.env` value is needed, on 401/403, or to store, list, search or inject credentials with the local `secrets` CLI.
license: MIT
metadata:
  author: Fei Su <1448772+acefei@users.noreply.github.com>
  tags: credentials
---

# Secrets CLI

## Purpose

Ask the local store first. Ask the user last. Pass credentials to the command, never through chat.

## Prerequisites

Check that `secrets` and its encrypted store are available:

```bash
command -v secrets            # not found -> see Troubleshooting
secrets list                  # one name per line; non-zero if key/store missing
```

`secrets list` failing means no store or no key, not "no secrets". Report which.

## Instructions

### Phase 1 - Find the name

Names are env-var style (`GITHUB_TOKEN`). Search before concluding a credential is absent:

```bash
secrets search 'jira|atlassian'    # regex over NAMES only, case-insensitive
```

Try aliases (`GH_TOKEN` vs `GITHUB_TOKEN`) first.

### Phase 2 - Use the value without exposing it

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

### Phase 3 - Only now, ask the user

If the name is absent, say what is missing and what it is for. The user runs `secrets set NAME` themselves
(hidden prompt), then continue with Phase 2. Never ask them to paste the value. If they paste one anyway, use it,
say it is now in the transcript, and suggest they rotate it.

## Examples

For a 401 from Jira, search `secrets search 'jira|atlassian'` for matching names. If a name matches the client's expected variable, retry the read with `secrets exec -- <cmd>`.

## Troubleshooting

If the CLI is missing, say so. The user installs `utility/secrets` from [dotfiles-mise](https://github.com/acefei/dotfiles-mise) with `sops`, `age` and `jq` supplied by `mise`. No plaintext fallback.

## Limitations

- Never print, log or write a secret value, or pass one as a command-line argument.
- Never read, print or commit the age key (`$SOPS_AGE_KEY_FILE`, default `~/.config/mise/age.txt`).
- Before staging the encrypted store (`$SECRETS_FILE`, default in `~/.config/mise/`), verify the path is the store, not the key.
