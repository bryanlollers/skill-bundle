---
name: error-handling
description: "Designs how code detects, reports, retries, and recovers from failures, including timeouts and user-facing error messages. Use when calling networks, files, or other services, when adding try/catch or retry logic, when errors are swallowed or crash the app, or when the user mentions exceptions, retries, timeouts, or 'handle errors'."
---

# Error Handling

## Goal
Make every failure either recovered from safely or reported clearly, with enough context to act on, and never silently ignored.

## Why
Unhandled errors crash processes, and swallowed errors turn into corrupt data and bugs nobody can trace. Blind retries can make an outage worse by flooding a struggling dependency.

## Error Handling Techniques
- Catch an error only where you can do something useful: recover, add context, or turn it into a clear response. Otherwise let it propagate.
- Set a timeout on every network call. A call with no timeout can hang a worker forever.
- Retry only transient failures, and only for operations that are safe to repeat, with exponential backoff, jitter and a limit. Check what the client library already does: its default timeout and built-in retries vary, and stacked retries multiply.
- Keep the original error when wrapping, and log it once at the boundary, not at every layer.
- Show users what happened and what they can do, never stack traces or internal details.

Example in Python:

```python
try:
    order = repo.load(order_id)
except DatabaseTimeout as e:
    raise OrderUnavailable(order_id) from e   # add context, keep the cause
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Wrap it in try/catch so it doesn't crash." | A swallowed error hides the bug and leaves the system in an unknown state. Crashing loudly is often safer. |
| "Just retry until it works." | Retrying non-idempotent writes duplicates them, and unlimited retries pile onto a failing service. |
| "That call never fails." | Every network, disk and parse operation fails eventually, usually in production. |

## Red Flags
- Empty catch blocks, or catches that only log and continue.
- Catching the broadest error type around large blocks of code.
- Network calls with no timeout, or retries with no limit or backoff.
- Raw exception messages or stack traces shown to users.
