---
name: code-review
description: "Inspects diffs and files for defects, regressions, missing safeguards, and maintainability problems, and reports ranked, actionable findings. Use when a pull request or local diff is ready for review, when the user asks to 'review', 'look over', or 'check' code, or before merging changes to critical paths such as auth, payments, or data migrations."
---

# Code Review

## Goal
Evaluate every change for correctness, readability, architecture, security and performance. Report the real problems ranked by severity with a concrete fix for each.

## Why
Bugs caught in review cost far less than bugs caught in production. A focused review that names the failure scenario, not just style opinions, gives the author something they can act on right away.

## Review Techniques
- Report each finding with the input or state that triggers the failure, not just "this looks wrong". For a maintainability finding, name the concrete cost instead, such as "the next change to this rule must be made in three places", and rank it below real defects.
- Read enough of the surrounding code to confirm a finding is real before reporting it. Before calling architecture clean, search the project for code that already does the same thing, using the change's key terms, constants and nearby files. If you didn't search, say that axis is unchecked.
- Drop a finding when you can't name a failure or a concrete cost, even as a `Nit:`. That includes names you would only prefer differently, and style that a linter or formatter enforces.
- Evaluate every change on all five axes, including what it removed. Go deeper where the diff carries risk.
- Never invent a finding to fill an axis. Name the axes with no findings in one closing line, along with anything you couldn't check.
- For changes to payments, permissions, stored data, jobs, webhooks, caching or shared interfaces, see [High-risk changes](references/high-risk-changes.md). Small, self-contained changes don't need it.

| Axis | Always check |
|---|---|
| Correctness | It does what was asked. Errors, empty input and boundaries are handled. Running twice or at the same time doesn't duplicate or lose work. Old and new code both work during a deploy. Tests would fail if the change were reverted. |
| Readability | Names and comments match what the code does, the main path is easy to follow, and no dead code is left. |
| Architecture | It follows existing patterns, reuses existing helpers, adds no unneeded layers, and breaks no caller. |
| Security | Access is checked per record, callers can't set restricted fields, and input can't reach a query, command or file path unchecked. Webhooks are verified before they're trusted. Nothing sensitive is exposed, logged or cached across customers. |
| Performance | No query or call per item, including inside helpers a loop calls. No unbounded results or memory use. New filters and sorts on large tables have an index. No long lock on a large table, and no slow work inside a request or transaction. Every external call has a timeout. |

Finding format:

```markdown
**Critical: Off-by-one drops the last page of results** — `src/api/list.ts:42`
Failure: with 101 items and page size 50, page 3 returns empty because `<` should be `<=`.
Fix: change the loop bound to `i <= lastPage`.
```

Start each title with the prefix that tells the author what to do, and list findings in this order:

| Prefix | Meaning | Author action |
|---|---|---|
| `Critical:` | Security vulnerability, data loss or broken functionality | Blocks merge. Fix first. |
| (no prefix) | Required change | Must address before merge. |
| `Optional:` / `Consider:` | Suggestion with a concrete benefit | Worth considering, not required. |
| `Nit:` | Minor issue with a small but concrete cost | May ignore. |
| `FYI:` | Context for future reference, not a defect, so it needs no failure or fix | None. |

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The tests pass, so it's fine." | Tests cover what the author thought of. Review exists for what they didn't. |
| "It's a small diff." | Small diffs in auth, payments or migrations cause big outages. Review by risk, not by size. |
| "I'll flag everything just in case." | Noise buries the real bugs and trains authors to ignore reviews. Report only confirmed issues. |

## Red Flags
- Findings other than `FYI:` with no file:line reference, or with neither a failure scenario nor a concrete maintenance cost.
- A review that is mostly formatting and naming comments.
- An axis that is neither covered by a finding nor named as clean or unchecked.
- No mention of how the change handles errors, empty input or concurrency.
