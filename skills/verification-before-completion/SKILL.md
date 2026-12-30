---
name: verification-before-completion
description: "Establishes whether finished work meets its acceptance criteria, with current evidence for each one and a clear list of what is unverified. Use when deciding if a feature or fix is complete, when handing over work against agreed requirements, or when the user asks 'is this done?', 'is this ready to ship?', 'did you verify it?', or 'does this meet the requirements?'."
---

# Verification Before Completion

## Goal
Give an honest verdict on whether the work is complete, with evidence from the current revision for each acceptance criterion and every gap stated.

## Why
"Done" is often claimed from memory, from a run made before the last edit, or from tests that never touch the requirement. The gap then surfaces in production, after people have already relied on the claim.

## Verification Techniques
- Judge against the request's own criteria, not the list of changes made. If none are written down, derive them from the request and say that you did.
- Use evidence from the code as it is now, including uncommitted changes. Any later edit that could affect a result makes that result stale, so run the check again.
- Match the evidence to the claim. A passing build or type check doesn't show behavior, and a passing suite covers a criterion only if some test exercises it.
- Read the output, not just the exit code: how many tests ran, which were skipped, and whether the check reached the changed code.
- Mark each criterion verified, failed or not verified. Never call the work ready while a required one is failed or not verified. Say what would settle it, and note where the test environment differs from production.

Report format:

```markdown
**Verdict: not ready.** 1 of 3 criteria is unverified.
| Criterion | Status | Evidence |
|---|---|---|
| Expired links are rejected | Verified | `test_expired_link` passes at a1b2c3d |
| Owner can revoke a link | Verified | Revoked one locally, next request returned 403 |
| Works with production storage | Not verified | Only run against local disk. Needs a staging check. |
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The tests passed earlier." | They passed for different code. Run them again on the current revision. |
| "All tests are green, so it's done." | Green tests say nothing about a criterion that no test covers. |
| "It should work, the change is simple." | "Should" means it wasn't checked. Check it, or report it as not verified. |

## Red Flags
- "Done" or "ready" with no command, output or observation behind it.
- Evidence that predates the last relevant edit.
- A criterion that is missing from the report, or unverified work mentioned only in passing.
- Skipped, filtered or zero tests reported as a pass.
