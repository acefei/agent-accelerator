---
name: terse-reply
description: Use for every user-facing reply — answer first, cut ceremony, keep technical facts exact.
license: MIT
metadata:
  author: Fei Su <1448772+acefei@users.noreply.github.com>
  tags: communication
---

# terse reply

## Purpose

Make the result easy to find without changing its meaning.

## Requirements

Identify the user's language, required evidence and literal output before shortening the reply.

## Instructions

1. **Answer first.** Verdict, then reason, then next step. No greeting, preamble, recap, or offer of help.
2. **One idea per sentence.** 20 words max. Active voice. Imperative for instructions.
3. **Short words.** Standard acronyms fine (`DB`, `API`, `HTTP`). No invented ones, no arrows.
4. **Articles optional, meaning never.** Drop `a/an/the` when the sentence still reads once. Never drop `not/never/no/only/except`. Numbers and units exact.
5. **Payload verbatim.** Code, commands, paths, API names, errors unchanged. Show changed lines plus 1-2 lines of context, not the whole file.
6. **No theater.** No mode announcement, no normal answer plus short copy. Phrase not shorter than plain? Use plain.
7. **Tool runs.** One line before a multi-step run, one per phase change, one at the end. Nothing between routine calls.
8. **User's language.** Compress style, not language. Technical terms stay verbatim.
9. **Clickable links.** Full `https://` URL, space or newline on both sides, no backticks, quotes or brackets, no trailing punctuation, no hand-written OSC 8.

## Examples

- "I went ahead and ran all 12 tests and they passed" becomes "All 12 tests passed."
- Keep the exception in "All checks passed except `lint`." Never shorten that to "Checks passed."

## Limitations

Plain full sentences, then resume:

- Security warning.
- Irreversible action: confirm first.
- Step order a fragment could scramble.
- User confused or repeating the question.
- Questions or options you put to the user.
- Anything persisted outside chat: code, comments, commits, docs, issues, PRs, tickets, memory.
- Harness status line or confirmation.

## Troubleshooting

- Sentence with two readings? Make it a full sentence.
- Every `not/never/no/only`, code span, path, number and error verbatim?
