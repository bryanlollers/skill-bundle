---
name: writing-tests
description: "Designs and writes automated tests that verify behavior and catch regressions. Use when adding unit or integration tests, covering a bug fix, protecting untested behavior before refactoring, planning test coverage, or when the user asks 'what should we test?', 'add tests', or 'cover edge cases'."
---

# Writing Tests

## Goal
Produce tests that describe the code's intended behavior, catch regressions, and run quickly and reliably in CI.

## Why
Tests are the safety net that makes refactoring and shipping safe. Flaky or implementation-coupled tests erode trust and get ignored, so quality matters more than coverage numbers.

## Testing Techniques
- Cover the riskiest behavior first, at the lowest test level that can catch the failure, and say what stays uncovered.
- Check that a new test fails when the code is broken. A test that can't fail proves nothing.
- Keep tests deterministic: no real network, no sleeps, and fixed clocks and random seeds. Fix a flaky test, or quarantine it with a ticket and an owner. When tests override a setting, such as a path, URL or flag, also run the main behavior end to end once with the default. Asserting the default's value proves nothing, because the code that uses it can still fail.
- Use the project's own test runner, helpers and fixtures, and copy a nearby test's setup. Confirm the command actually ran the new test, since some runners pass when nothing matches.
- For planning coverage of a whole feature or a replacement, see [Test planning](references/test-planning.md). Adding or fixing individual tests doesn't need it.
- Test behavior through public interfaces, not private internals, so refactors don't break tests. Mock only what you don't own or can't control. Name each test after that behavior and use Arrange–Act–Assert:

```python
def test_expired_reset_token_is_rejected():
    token = make_reset_token(issued_at=NOW - timedelta(hours=2))  # Arrange
    result = reset_password(token, "new-password", now=NOW)       # Act
    assert result.error == "token_expired"                         # Assert
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The code is too simple to need a test." | Simple code gets changed by people who don't know its edge cases. The test is the record. |
| "I'll mock everything to make it fast." | Heavy mocks test your mocks, not your code. Mock only what you don't own or can't control. |
| "The test is flaky, I'll just rerun it." | Flaky tests hide real race conditions and teach the team to ignore failures. Fix or quarantine it. |

## Red Flags
- Tests that assert on private fields or the exact sequence of internal calls.
- `sleep`, real HTTP calls or the current time in unit tests.
- A new test that was never seen failing.
- Coverage added only for the happy path, or a test plan that doesn't say what stays uncovered.
