---
name: system-design
description: "Designs system architectures that meet scale, reliability, and cost needs, with explicit trade-offs. Use when starting a new service, when deciding how to split a system or connect its parts, when the current architecture can't meet its load or availability needs, or when the user asks for an architecture, a design doc, or 'how would you build X?'."
---

# System Design

## Goal
Produce an architecture that meets functional and non-functional requirements, with the key trade-offs made explicit.

## Why
Architecture decisions are the most expensive to reverse. Thinking through scale, failure modes, and data flow up front prevents costly rewrites and outages later.

## System Design Techniques
- Write down the numbers first: requests per second, data size, latency target and availability target. If nobody has them, propose estimates, mark them as unconfirmed, and say which choices depend on them.
- Name what happens when each dependency is slow or down. Set a timeout for every remote call, and state what the caller does when it fails. Retry only transient failures of operations that are safe to repeat, with backoff and a limit.
- Make message consumers idempotent. Queues deliver at least once, so the same event will arrive twice.
- Pick the authentication and authorization model (sessions, OAuth/OIDC tokens, roles or attributes) as part of the design, not after the endpoints exist.
- Choose the simplest design that meets the numbers, and split off a service only for a need you can name. Record each major decision with the options rejected and why, so it can be revisited when the constraints change.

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
