---
name: test-driven-development
description: "Drives new code from failing tests, so every behavior exists because a test demanded it. Use when the user asks for TDD, test-driven development, test-first coding, or 'red-green-refactor', when they want tests written before the implementation of a feature, or when the project's contribution rules require test-first work."
---

# Test-Driven Development

## Goal
Produce code in which every behavior was demanded by a test that failed first, with a design kept clean while the tests pass.

## Why
A test written after the code tends to confirm what the code does, mistakes included. Seeing the test fail first proves that it can catch the missing behavior, and writing only what it demands keeps out code nobody asked for.

## Test-Driven Techniques

| Rule | What to do and why |
|---|---|
| See the test fail before writing the code | Run it and read the failure. It must fail because the behavior is missing, not because of a typo, a bad import or broken setup. If it passes at once, the behavior already exists or the test checks nothing. |
| Add one behavior at a time | Write one test, see it fail, make it pass, and only then write the next. Keep the other cases as a list, not as tests, even when they are all known and small. A batch of failing tests commits you to a design before you've learned from the first one, and hides cases that never failed on their own. |
| Write only enough code to pass | Leave out options and branches that no test needs. If the code is too specific, add another example that forces the general rule. |
| Refactor only while every test passes | Run the related tests after each change. Restructuring on a failing test hides which change broke what. |
| Take expected values from the requirement | Never copy them from the code's output, and never weaken, skip or delete a test to make it pass. If the test itself is wrong, say why and fix it before the code. |
| Test through the public interface | Tests tied to internals break during refactoring. If a test is hard to write, treat that as a sign the interface needs work. |
| Be honest about the order | If code came first, say so. To recover, remove or disable that behavior, see the test fail, then restore it. Never discard the user's own work to do this. |

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I know it would fail, so I don't need to run it." | Tests often pass, or fail for the wrong reason, on the first run. Only running it shows which. |
| "I'll write the code now and add the tests after." | That can produce good tests, but it isn't TDD, and the user asked for the tests to lead. |
| "I'll write all the tests first to save time." | The first passing test usually changes what the next one should look like. |

## Red Flags
- New behavior with no test, or a test that was never seen failing.
- An assertion loosened or a test skipped in the same change that makes the suite pass.
- Code paths or parameters that no test uses.
- A claim of TDD with no record of a failing run.
