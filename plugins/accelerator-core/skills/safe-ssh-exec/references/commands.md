# Commands and login shells

Use the verified `SSH` array from the skill. For a simple read, run `"${SSH[@]}" -- "$host" 'df -h'`.
On `Permission denied (publickey)` stop. The user can set up a passphrase-protected Ed25519 key, an agent and `ssh-copy-id`.

Profile functions defined in `~/.bash_profile` need a login shell. Send a script on stdin with a quoted delimiter:

```bash
{ printf 'name=%q\n' "$name"; cat <<'EOF'; } | "${SSH[@]}" -- <host> 'bash -l -s'
my_profile_function "$name"
EOF
```

- A command that reads stdin eats the rest of the script: add `</dev/null`. No `set -e` (`~/.bash_logout` can turn `exit 0` into 1): use `cmd || exit N`.
- Keep long jobs attached by default. If a job must survive disconnects, confirm the launch command, log path and stop procedure first. Use the host's job runner, report the job ID and verify progress from the log.
