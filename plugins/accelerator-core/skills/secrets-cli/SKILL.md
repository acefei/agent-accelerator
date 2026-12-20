---
name: secrets-cli
description: Use the secrets CLI to find, store or inject credentials (auth tokens, passwords, API keys, logins, .env) or handle HTTP 401/403.
---

# Secrets CLI

## Purpose

Use the encrypted local store before asking the user. Pass credentials to the command, never through chat.

## Prerequisites

Check `command -v secrets`, then `secrets list` (names only). A missing store or key is an error, not an empty list. Report which failed.

## Instructions

1. Search names with `secrets search 'jira|atlassian'` (case-insensitive regex). Check aliases such as `GH_TOKEN` and `GITHUB_TOKEN`.
2. If absent, explain which name the command needs and why. Have the user run `secrets set NAME` at the hidden prompt. Never ask for a pasted value. If one appears in chat, warn that it is exposed and recommend rotation.
3. Run `secrets exec -- <cmd> <args>`. Use `secrets exec --pristine -- <cmd>` to omit the rest of the environment. For a named subset or stdin-only client, see [other input methods](references/inputs.md).

## Examples

After a Jira 401, check that the stored name matches the client's expected variable before retrying the read.

## Troubleshooting

If the CLI is missing, say so. The user installs `utility/secrets` from [dotfiles-mise](https://github.com/acefei/dotfiles-mise) with `sops`, `age` and `jq` supplied by `mise`. No plaintext fallback.

## Limitations

- Never print, log or write a secret value, or pass one as a command-line argument.
- Never read, print or commit the age key (`$SOPS_AGE_KEY_FILE`, default `~/.config/mise/age.txt`).
- Before staging the encrypted store (`$SECRETS_FILE`, default in `~/.config/mise/`), verify the path is the store, not the key.
