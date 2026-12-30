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
### Remove the cause
Find what made the mistake possible, not just what went wrong. Fix that where you can, so there is less left to check.

| Mistake | What made it possible | Fix |
|---|---|---|
| Swapped two arguments of the same type | The call accepts them in any order | Require named arguments |
| Passed seconds to a timeout in milliseconds | The name hides the unit | Rename `timeout` to `timeout_ms` |
| Edited a generated file | Nothing marks it as generated | Have the generator add a 'do not edit' header that names the source |

### Use the strongest check that fits
Take the first row that can catch the mistake:

| Check | Fits when | Example |
|---|---|---|
| Type or schema constraint | The wrong value or state can be ruled out | A `UNIQUE` constraint after duplicate accounts were created |
| Test | The code gives a wrong result | A test that an expired coupon is rejected |
| Lint rule or script | The code works but breaks a convention | A rule that blocks imports of a deprecated client |
| Rule in the project's agent instruction file | Nothing automatic can detect it | "Ask before changing the wording of legal text" |

### Prove that it catches the mistake
A check never seen failing proves nothing. Run it on the original mistake and on the fix, and report both results:

```text
Mistake restored: FAIL  src/orders.py:3: from legacy_http import get
Fix applied:      PASS
```

If it passes on the mistake, look for a wrong path, a pattern that is too narrow, or a test the runner never picked up.

### Run it on every change
Put the check where the project already runs checks: the test suite, linter config, pre-commit hooks or CI workflow. One that has to be run by hand will be forgotten, just like the mistake. For example, a new `scripts/check-imports.sh` does nothing until a hook or CI job calls it.

### Keep it narrow and explain the failure
Match only the mistake, because a check that blocks valid code gets switched off. Put the reason and the fix in the error message, so the next reader knows what to do:

```bash
# CI: block the deprecated HTTP client (see ADR 0012)
if grep -rnE "^[[:space:]]*(from|import) legacy_http([. ]|$)" src/; then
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
