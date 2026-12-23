---
name: mistake-prevention
description: "Turns mistakes the agent made, or was corrected for, into automated checks so the same mistake can't happen again. Use when the user corrects the agent or says 'you did this again', when a change is reverted or rejected for a repeatable reason, when the agent notices it broke a project convention, or when the user asks to 'make sure this doesn't happen again'."
---

# Mistake Prevention

## Goal
End every repeatable mistake with a check that fails if it happens again, not just an apology or a promise to do better.

## Why
An agent starts each session with no memory of past corrections, so a lesson that lives only in a conversation is lost. A check in the project enforces the lesson for every future agent and person, every time.

## Prevention Techniques
- Find what made the mistake possible, not just what went wrong. Fix the cause where you can, such as an unclear name or a missing default.
- Use the strongest check that fits, in this order: a type or schema constraint, a test, a lint rule or script run in CI or a pre-commit hook. Write a rule in the project's agent instruction file only when the mistake can't be checked automatically.
- Show that the check fails on the original mistake and passes on the fix. A check never seen failing proves nothing.
- Put the check where it already runs on every change: the existing test suite, linter config, pre-commit hooks or CI workflow. A check that has to be remembered and run by hand will be forgotten, just like the mistake.
- Keep each check narrow, and put the reason and the fix in its error message so the next reader knows what to do.

```bash
# CI: block the deprecated HTTP client (see ADR 0012)
if grep -rn "from legacy_http import" src/; then
  echo "Use app.http.Client instead of legacy_http (ADR 0012)." >&2
  exit 1
fi
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll remember next time." | The next session starts without this conversation. Only what's in the project persists. |
| "It was a one-off." | If it was easy to do once, it's easy to do again, for an agent or a person. |
| "A note in the instructions file is enough." | Notes get skimmed and lost in long files. A failing check can't be ignored. |

## Red Flags
- A correction acknowledged with no check, test or rule added.
- The same correction given more than once.
- A new check that was never seen failing, or that no test run, hook or CI job runs.
- Instruction-file rules that could have been a test or lint rule.
