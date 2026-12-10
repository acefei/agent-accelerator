---
name: herdr-router
description: Before any Herdr request (create or control a workspace, space, tab or pane; start, message or wait on an agent; run a command in another terminal), detect whether you are in the herdr TUI or the Herdr desktop app and read that product's manual. Skip when Herdr is not involved.
---

# Herdr router

Herdr is two products. They take different commands, IDs and manuals, and set different environment
variables, so find out which one you are in before you run anything. The manual of each product ships in its
own binary, so read it from there instead of writing syntax from memory: it changes with every release.

## 1. Detect

```bash
printf 'HERDR_ENV=%s HC_TERMINAL_ID=%s\n' "${HERDR_ENV:-}" "${HC_TERMINAL_ID:-}"
```

| You see | You are in | Read, in full, once per session |
| --- | --- | --- |
| `HERDR_ENV=1` | a pane of the **herdr TUI** | `herdr --skill`. Targets are `--current` and IDs such as `w1`, `w1:t1`, `w1:p1`. |
| `HC_TERMINAL_ID` set | a terminal of the **Herdr desktop app** | `herdr-app --skill` (spaces, tabs, panes) and `hc --skill` (start, read, message and wait on terminals and agents). `$HC_TERMINAL_ID` is your address; it is not a pane ID. |
| both | ambiguous | Ask the user which one they mean. |
| neither | outside both: tmux, a plain terminal, a background job | Section 2. |

## 2. Outside both

Both checks only read:

```bash
herdr status          # the TUI server: "status: running" or "not running"
herdr-app status      # the desktop app: prints the window layout; fails when no window is open
```

- Exactly one is running and the user asked for a workspace, space, tab or pane: use it, read its manual (section 1),
  and say which you chose.
- Both or neither: ask. Never start, stop or restart a server or the app, and never run bare `herdr` or `herdr-app`
  to look around: that opens the UI.
- Never export `HERDR_ENV=1` or `HC_*` yourself. The app that owns the terminal sets them. A launcher that wraps the
  agent (for example with `secrets exec`) normally passes the environment through, so a missing variable means the
  agent did not start inside Herdr.

## 3. Words

| The user says | TUI | Desktop app |
| --- | --- | --- |
| workspace, space | `herdr workspace create` (`herdr worktree create` for a git worktree) | `herdr-app do space.new` |
| tab | `herdr tab create` | `herdr-app do tab.new` |
| pane, split | `herdr pane split` | `herdr-app do pane.split` |
| run an agent there | `herdr agent start` | `hc run --bg`, or `--argv` and `--task` on `space.new` / `tab.new` |

A bare "create a workspace" means a new workspace or space, not only a pane.

## 4. Rules for both

- Create only what the user asked for. Give each new workspace, space or tab an explicit name, such as a ticket key.
- Do not take focus (`--no-focus`, `--focus false`) unless the user asks to be moved.
- Take IDs from a command's JSON output or from `ls`. Never guess one or reuse one from another session.
- Close or stop only what you created. Never stop the server, the core or the app.
- Put an agent's first task in the launch (`--task`, or the task argument of `hc run`): a message sent to an agent
  that is still booting can be dropped.
- A new agent may stop at a "trust this folder" dialog. Report it to the user; do not answer it.
- Read a new terminal's state (`hc get`, `hc read`, `herdr agent get`) before you say it is running.
