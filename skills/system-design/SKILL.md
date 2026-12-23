---
name: system-design
description: "Designs scalable, reliable system architectures with explicit trade-offs. Use when starting a new service, when an existing system hits scale, reliability, or cost limits, or when the user asks for an architecture, a design doc, or 'how would you build X'."
---

# System Design

## Goal
Produce an architecture that meets functional and non-functional requirements, with the key trade-offs made explicit.

## Why
Architecture decisions are the most expensive to reverse. Thinking through scale, failure modes, and data flow up front prevents costly rewrites and outages later.

## System Design Techniques
- Write down the numbers first: requests per second, data size, latency target and availability target. Without them, every choice is a guess.
- Name what happens when each dependency is slow or down. Set a timeout, a retry policy with backoff, and a fallback for every remote call.
- Make message consumers idempotent. Queues deliver at least once, so the same event will arrive twice.
- Pick the authentication and authorization model (sessions, OAuth/OIDC tokens, roles or attributes) as part of the design, not after the endpoints exist.
- Record each major decision with the options rejected and why, so it can be revisited when the constraints change.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "We'll need microservices to scale." | Most systems never outgrow a well-structured monolith, and splitting too early adds network failures and deploy coordination for nothing. |
| "The network is reliable enough." | Calls between services time out, retry and duplicate. A design that assumes they don't fails under load. |
| "We can figure out the failure cases later." | Failure handling shapes the data model and the APIs. Added later, it means a rewrite. |

## Red Flags
- A design with no stated load, latency or availability targets.
- Remote calls with no timeout, or retries with no backoff or limit.
- A queue consumer that isn't safe to run twice on the same message.
- A new component or service whose reason for existing isn't written down.
