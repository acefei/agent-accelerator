---
name: herdr-router
description: Herdr workspace, space, tab and pane work - create or control them, start, message or wait on an agent in one, run a command in another terminal. Picks the herdr TUI or the desktop app (herdr-app, hc) and reads that product's manual.
---

# Herdr router

Herdr is two products with different commands, IDs and manuals. Name the product first, then take every command
from its manual (its binary prints the one for the installed version). The TUI says workspace; the desktop app says
space. A bare "create a workspace" asks for a new workspace or space, not a pane.

## 1. Detect

```bash
printf 'HERDR_ENV=%s HC_TERMINAL_ID=%s\n' "${HERDR_ENV:-}" "${HC_TERMINAL_ID:-}"
```

| You see | Product | Read in full |
| --- | --- | --- |
| `HERDR_ENV=1` | herdr TUI | `herdr --skill`. Targets are `--current` and IDs such as `w1`, `w1:t1`, `w1:p1`. |
| `HC_TERMINAL_ID` set | Herdr desktop app | `herdr-app --skill` (spaces, tabs, panes) and `hc --skill` (terminals and agents). `$HC_TERMINAL_ID` is your address, not a pane ID. |
| both | ambiguous | Ask the user which one. |
| neither | outside both: tmux, a plain terminal, a background job | Section 2. |

Done when one product is named and its manual read in full, once per session.

## 2. Outside both

Look with these two read-only commands. A bare `herdr` or `herdr-app` opens the UI.

```bash
herdr status          # the TUI server: running or not
herdr-app status      # the desktop app: the running window's layout
```

- Exactly one is running: that is the product. Say which, then read its manual (section 1).
- Both or neither: ask the user.
- The terminal's owner sets `HERDR_ENV` and `HC_*`. A launcher around the agent (for example `secrets exec`) passes them through, so a missing variable means the agent did not start inside Herdr; say so, leave them unset.

## 3. Gotchas

- A new space or tab needs no new clone or worktree; reuse the current task's checkout. When isolation is needed,
  prepare a worktree with plain Git and pass its path explicitly as the product's folder argument, never Herdr's default worktree directory; if that is not possible, ask before proceeding. Keep the original checkout's branch, index and changes.
- Done means observed: read the new terminal's state (`hc get`, `hc read`, `herdr agent get`) before reporting it
  running.
- Remote writes, including remote agent launches, need confirmation of target and effects first.
- A new agent may stop at a "trust this folder" dialog: report it and wait.
- Close only what you created. The server, the core and the app keep running.
