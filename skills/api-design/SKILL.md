---
name: api-design
description: "Designs consistent, versionable REST or RPC APIs with clear resources, error models, and contracts. Use when creating new endpoints, when changing request or response shapes of an existing API, or when the user asks to design, spec, or review an API or OpenAPI document."
---

# API Design

## Goal
Define an API that is predictable for clients, documented as a contract, and able to evolve without breaking existing consumers.

## Why
An API is a long-lived promise. Inconsistent naming, vague errors, or breaking changes cost every client team time and erode trust, and they're expensive to undo once clients depend on them.

## API Design Patterns
- Once clients depend on an API, change it only by adding to it. Renaming or removing fields needs a new version.
- Make retried writes safe with idempotency keys.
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
- A field renamed or removed without a version bump.
- Different error shapes on different endpoints.
- POST endpoints that create duplicates when retried.
