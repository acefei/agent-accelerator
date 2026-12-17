# accelerator-dev

Developer workflow skills for the **agent-accelerator** marketplace.

| Skill | Use when |
|-------|----------|
| `flame-mantra` | Everyday refactoring: deleting dead code, redundant abstractions, and unused dependencies without changing behavior. |
| `gh-review-artifact` | Explaining your existing PR to reviewers, or preparing changes and creating or reusing a PR with a reviewer walkthrough. |
| `systematic-debugging` | Finding root cause of host or guest crashes, hangs, and performance regressions. |
| `receiving-code-review` | Evaluating review feedback before implementing it. |
| `topcoder` | Coding, CLI, UI, and product rules: correctness, complexity, edge cases, simplicity, and craft. |

## Install

```bash
claude plugin install accelerator-dev@agent-accelerator
```

## PR review artifacts

```text
/accelerator-dev:gh-review-artifact https://github.com/OWNER/REPO/pull/123
/accelerator-dev:gh-review-artifact create a PR for these changes
/accelerator-dev:gh-review-artifact open a draft PR against release/2
```

For an existing PR, add `local only` to skip the publishing offer. A missing URL never implies permission to open a PR.

On an explicit creation request, the skill reuses a matching open PR or proposes a new one, ready for review unless you request a draft. It asks separately before committing, pushing, creating the PR and publishing the artifact. It returns the PR URL and builds the walkthrough from the verified remote commit.

Show reviewers where to start, which behavior changed, and where you need feedback. This skill neither reviews someone else's PR nor requests reviewers on GitHub.

The report explains what the PR changed. It never replaces repository or Confluence documentation. Keep feature specifications and design decisions there. The report links to those docs and flags missing or outdated information.

The HTML report stays local unless you approve publishing it as `gh-pr-walkthrough` on the target PR. If the official [gh-pr-artifact extension](https://github.com/github/gh-pr-artifact) is missing or the [GitHub preview](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/adding-artifacts-to-a-pull-request) is disabled, you get the file path and a website reminder. The skill installs nothing.

## Tests

See [CLAUDE.md](../../CLAUDE.md#validate).

## Attribution

The PR walkthrough combines Geoffrey Litt's [explain-diff](https://gist.github.com/geoffreylitt/a29df1b5f9865506e8952488eac3d524/126e7fe9eecaafadfe1ac8bb183d135812b608f2) approach to teaching a diff, Dex Horthy's [show-me](https://www.humanlayer.dev/blog/show-me-skill) approach to choosing visuals, and Lauren Tan's [how](https://github.com/poteto/how/tree/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how) and [pstack](https://github.com/cursor/plugins/tree/21fd23b108e61ccfbc99f48a07a3168dbec8e052/pstack/skills/teach) approach to tracing behavior and explaining decisions.

Skills adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills), pinned at commit `22f0b46`, then compressed to the marketplace's terse style. MIT License, Copyright (c) 2025 Jesse Vincent. See [LICENSE](LICENSE).
