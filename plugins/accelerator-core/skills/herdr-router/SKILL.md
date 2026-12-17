---
name: herdr-router
description: Use for Herdr (TUI, herdr-app, hc) to create or control workspaces, spaces, tabs and panes, run commands in another terminal, or start, message or wait for agents.
license: MIT
metadata:
  author: Fei Su <1448772+acefei@users.noreply.github.com>
  tags: herdr
---

# Herdr router

## Purpose

Route the request to the right Herdr product. The TUI and desktop app use different commands and IDs.

## Prerequisites

Take every command from the installed product's own CLI manual, not from the other product.

## Instructions

Run the environment check first. Name the product, then read its manual in full once per session.

```bash
printf 'HERDR_ENV=%s HC_TERMINAL_ID=%s\n' "${HERDR_ENV:-}" "${HC_TERMINAL_ID:-}"
```

| You see | Product | Read in full |
| --- | --- | --- |
| `HERDR_ENV=1` | herdr TUI | `herdr --skill`. Targets are `--current` and IDs such as `w1`, `w1:t1`, `w1:p1`. |
| `HC_TERMINAL_ID` set | Herdr desktop app | `herdr-app --skill` (spaces, tabs, panes) and `hc --skill` (terminals and agents). `$HC_TERMINAL_ID` is your address, not a pane ID. |
| both | ambiguous | Ask the user which one. |
| neither | outside both: tmux, a plain terminal, a background job | Check both servers below. |

Before reporting a new terminal running, read its state with `hc get`, `hc read` or `herdr agent get`.

### Outside both

Look with these two read-only commands. A bare `herdr` or `herdr-app` opens the UI.

```bash
herdr status          # the TUI server: running or not
herdr-app status      # the desktop app: the running window's layout
```

- Exactly one is running: that is the product. Say which, then read its manual.
- Both or neither: ask the user.
- The terminal's owner sets `HERDR_ENV` and `HC_*`. A launcher around the agent (for example `secrets exec`) passes them through, so a missing variable means the agent did not start inside Herdr; say so, leave them unset.

## Examples

- "Create a workspace": create a workspace in the TUI or a space in the desktop app, not a pane.
- "Message the agent in the next pane": resolve the destination from the current layout, not from the sender's terminal ID.

## Limitations

- A new space or tab needs no new clone or worktree; reuse the current task's checkout. When isolation is needed,
  prepare a worktree with plain Git and pass its path explicitly as the product's folder argument, never Herdr's default worktree directory; if that is not possible, ask before proceeding. Keep the original checkout's branch, index and changes.
- Remote writes, including remote agent launches, need confirmation of target and effects first.
- Close only what you created. The server, the core and the app keep running.

## Troubleshooting

- If a status or manual command fails, report the error. A missing CLI does not prove the other product is running.
- A new agent may stop at a "trust this folder" dialog: report it and wait.
