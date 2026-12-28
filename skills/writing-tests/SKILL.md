---
name: writing-tests
description: "Writes focused unit and integration tests that pin down behavior, cover edge cases, and stay fast and deterministic. Use when fixing a bug (failing test first), before refactoring untested code, or when the user asks for tests, coverage, or a test suite."
---

# Writing Tests

## Goal
Produce tests that describe the code's intended behavior, catch regressions, and run quickly and reliably in CI.

## Why
Tests are the safety net that makes refactoring and shipping safe. Flaky or implementation-coupled tests erode trust and get ignored, so quality matters more than coverage numbers.

## Testing Techniques
- Before adding tests to a project, read [references/test-tools.md](references/test-tools.md) and complete its lookup step: every test tool detail the task needs gets a line in `docs/topics/testing.md` before you write tests.
- Test behavior through public interfaces, not private internals, so refactors don't break tests.
- Check that a new test fails when the code is broken. A test that can't fail proves nothing.
- Keep tests deterministic: no real network, no sleeps, and fixed clocks and random seeds.
- Name tests after the behavior and use Arrange–Act–Assert:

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
- Tests were written while a test tool detail they need had no line in the topic file.
- Tests that assert on private fields or the exact sequence of internal calls.
- `sleep`, real HTTP calls or the current time in unit tests.
- A new test that was never seen failing.
- Coverage added only for the happy path.
