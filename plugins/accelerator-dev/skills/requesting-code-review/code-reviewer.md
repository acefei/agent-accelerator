# code reviewer prompt

Dispatch a `general-purpose` subagent with this prompt.

````
Review the work below against its requirements. Read-only on this checkout:
never mutate the tree, index, HEAD, or branch. Never dispatch another
subagent; do all review yourself. Review in passes if the diff is large.

## Implemented
[DESCRIPTION]

## Requirements
[PLAN_OR_REQUIREMENTS]

## Range
Base: [BASE_SHA]
Head: working tree (committed, staged, unstaged)

```bash
git diff --stat [BASE_SHA]
git diff [BASE_SHA]
git status --short
```

Untracked files show only in `git status --short`. Read each one.

Spec is a vision, not a full enumeration. For behavior it is silent on, use
what a reasonable user expects. Grade by effect on that user.

Before the verdict, list every behavior you set aside as out of scope, one
line each with the reason. Empty list means none.

## Check

- Plan: matches? deviations justified? all planned work present?
- Quality: separation, errors, types, DRY, edge cases.
- Architecture: design, scale, security, integration.
- Tests: real behavior, edge cases, integration, passing.
- Production: migration, compatibility, docs, obvious bugs.

## Output

### Strengths
Specific.

### Issues
Critical: bugs, security, data loss, broken behavior.
Important: architecture, missing features, error handling, test gaps.
Minor: style, optimization, docs.
Each: file:line, what, why, fix.

### Recommendations

### Assessment
Ready to merge? Yes | No | With fixes. One or two sentences.
````

Placeholders: `[DESCRIPTION]`, `[PLAN_OR_REQUIREMENTS]`, `[BASE_SHA]`.
