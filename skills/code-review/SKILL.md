---
name: code-review
description: "Reviews diffs and files for correctness bugs, security issues, and maintainability problems, and reports ranked, actionable findings. Use when a pull request or local diff is ready for review, when the user asks to 'review' or 'look over' code, or before merging changes to critical paths such as auth, payments, or data migrations."
---

# Code Review

## Goal
Find real defects in changed code (logic errors, edge cases, security holes, broken contracts) and report them ranked by severity with a concrete fix for each.

## Why
Bugs caught in review cost far less than bugs caught in production. A focused review that names the failure scenario, not just style opinions, gives the author something they can act on right away.

## Review Techniques
- Report each finding with the input or state that triggers the failure, not just "this looks wrong".
- Read enough of the surrounding code to confirm a finding is real before reporting it.
- Skip style nits that a linter or formatter already enforces.

Finding format:

```markdown
**[critical] Off-by-one drops the last page of results** — `src/api/list.ts:42`
Failure: with 101 items and page size 50, page 3 returns empty because `<` should be `<=`.
Fix: change the loop bound to `i <= lastPage`.
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The tests pass, so it's fine." | Tests cover what the author thought of. Review exists for what they didn't. |
| "It's a small diff." | Small diffs in auth, payments or migrations cause big outages. Review by risk, not by size. |
| "I'll flag everything just in case." | Noise buries the real bugs and trains authors to ignore reviews. Report only confirmed issues. |

## Red Flags
- Findings with no failure scenario or file:line reference.
- A review that is mostly formatting and naming comments.
- No mention of how the change handles errors, empty input or concurrency.
