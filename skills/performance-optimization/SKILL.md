---
name: performance-optimization
description: "Measures performance bottlenecks and improves latency, throughput, CPU, and memory use. Use when a page, endpoint, report, or job is too slow or uses too much memory or CPU, when load tests miss their targets, when planning or running a load test, or when the user asks 'why is this slow?', 'make it faster', or 'how much traffic can this handle?'."
---

# Performance Optimization

## Goal
Improve latency, throughput, or resource use where it matters, with measured before/after numbers.

## Why
Intuition about where code is slow is usually wrong. Optimizing without measuring wastes effort and adds complexity; profiling points to the few hot spots that dominate the cost.

## Optimization Techniques
- Measure a baseline under realistic data and load before changing anything. If no target is set, propose one and mark it as unconfirmed. If no realistic environment is available, say what you measured on, and don't claim the result holds for production.
- Optimize only what a profiler shows is hot. Check algorithmic cost, N+1 queries and missing indexes before caching.
- Keep a change only if the re-measured numbers improve, and report the before/after figures.
- Load test against a production-like environment with realistic traffic mix and data volume, ramping up until latency or errors break the target. Report p95/p99 latency and error rate, not averages.
- Profile with a tool made for the project's runtime, on a production build. Debug builds and development modes have different hot spots.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "This is obviously the slow part." | Intuition about hot spots is usually wrong. Profile before you decide. |
| "Adding a cache will fix it." | A cache hides the cost and adds invalidation bugs. Remove the cost first. |
| "It's faster on my laptop." | Laptop numbers with toy data don't predict production. Measure with realistic data and load. |

## Red Flags
- Optimization changes with no before/after numbers.
- A new cache with no invalidation strategy.
- Code made more complex in a path the profiler never flagged.
- Capacity or load claims based on averages, a single request type, or an empty database.
