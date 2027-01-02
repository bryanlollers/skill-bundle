---
name: debugging
description: "Investigates unexplained failures and fixes their root cause, with a regression test. Use when something crashes, throws, hangs, stops working, or returns the wrong result and the cause is unknown, when a test fails for no obvious reason, or when the user says 'it doesn't work' or pastes a stack trace or error log."
---

# Debugging

## Goal
Find the root cause of a defect, not just a symptom, and fix it with a change that is verified to resolve the original reproduction.

## Why
Guess-and-patch debugging hides bugs instead of fixing them and often adds new ones. A reproduce → hypothesize → test loop is faster in the end and leaves a regression test behind.

## Debugging Techniques
- Reproduce the bug reliably before changing any code. If you can't reproduce it, compare the failing environment's versions, configuration and data with yours, and add logging that would capture the trigger. Report the cause as unconfirmed, and don't claim a fix.
- Test one hypothesis at a time, and change one thing per experiment.
- Fix the cause, not the symptom. A try/catch or null check that silences the error isn't a fix. In a production outage, restore service first, then find the cause.
- Leave behind a regression test, and prove it catches the bug. Run it against the unfixed code and see it fail for the reported reason, then see it pass with the fix. If the fix is already in, undo it temporarily or test a copy. Reproducing the bug another way doesn't prove the test works. If you can't run it, say so.
- When a bug appeared between two known versions, bisect instead of reading every diff:

```bash
git bisect start
git bisect bad                 # current commit has the bug
git bisect good v1.4.0         # last known good version
git bisect run npm test -- path/to/failing.test.ts
git bisect reset
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I can see the problem, no need to reproduce it." | Without a reproduction you can't prove the fix works, and the bug you saw may not be the one the user hit. |
| "Wrapping it in a try/catch fixes the crash." | It hides the crash. The bad state is still there and will fail later, somewhere harder to trace. |
| "It's a one-line fix, a test is overkill." | One-line bugs come back. The test costs minutes, and a regression costs another debugging session. |
| "It works on my machine now." | That means the trigger isn't understood yet. Find out what's different about the failing environment. |

## Red Flags
- Several unrelated changes made at once "to see if it helps".
- The fix adds a catch, retry, or null check at the point of failure without explaining why the value was bad.
- No failing test or reproduction steps in the change.
- "Fixed" is claimed without rerunning the original reproduction.
