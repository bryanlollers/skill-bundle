---
name: api-design
description: "Designs the contract an API exposes to its callers, including resources, error formats, and versioning. Use when adding REST or RPC endpoints, when changing the request or response shape of an existing API, when a change could break clients, or when the user asks to design or review an API, write an OpenAPI document, or 'rename this response field'."
---

# API Design

## Goal
Define an API that is predictable for clients, documented as a contract, and able to evolve without breaking existing consumers.

## Why
An API is a long-lived promise. Inconsistent naming, vague errors, or breaking changes cost every client team time and erode trust, and they're expensive to undo once clients depend on them.

## API Design Patterns
- Once clients depend on an API, add only optional request fields and new response fields. Removing or renaming a field, changing its type or meaning, or requiring a new request field needs a new version.
- Agree on the contract before building: resources, methods, status codes, fields and errors, in the project's spec format.
- Accept an idempotency key on every write that would create or charge twice if retried, and return the first result for a repeated key.
- Match the API's existing naming, pagination, versioning and error format, even if you'd choose differently for a new one. Check what the framework returns by default for validation errors and unknown routes, so those match too.
- Use one error body shape and one naming style across every endpoint:

```json
{
  "error": {
    "code": "order_not_found",
    "message": "No order with id 'ord_123' exists.",
    "details": { "orderId": "ord_123" }
  }
}
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Only our frontend uses it, so we can change it anytime." | Mobile apps, scripts and partners show up later, and old app versions stay installed for years. |
| "We'll document the contract after building it." | The implementation then becomes the contract, accidents included. Write the spec first. |

## Red Flags
- A field renamed, removed, retyped or newly required without a version bump.
- Different error shapes on different endpoints.
- POST endpoints that create duplicates when retried.
