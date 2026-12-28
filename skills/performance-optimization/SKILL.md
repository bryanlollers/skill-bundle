---
name: performance-optimization
description: "Finds and fixes measured performance bottlenecks in latency, throughput, memory, and CPU use. Use when a page, endpoint, query, or job is too slow or uses too much memory or CPU, when the user mentions latency, timeouts, high cloud bills, load testing, capacity, or 'make it faster', or when load tests miss their targets."
---

# Performance Optimization

## Goal
Improve latency, throughput, or resource use where it matters, with measured before/after numbers.

## Why
Intuition about where code is slow is usually wrong. Optimizing without measuring wastes effort and adds complexity; profiling points to the few hot spots that dominate the cost.

## Optimization Techniques
- Before choosing a profiler or running a load test, read [references/measuring.md](references/measuring.md), and complete its lookup step: every detail the task needs gets a line in `docs/topics/performance-testing.md` before you measure.
- Measure a baseline under realistic data and load before changing anything.
- Optimize only what a profiler shows is hot. Check algorithmic cost, N+1 queries and missing indexes before caching.
- Keep a change only if the re-measured numbers improve, and report the before/after figures.
- Load test against a production-like environment with realistic traffic mix and data volume, ramping up until latency or errors break the target. Report p95/p99 latency and error rate, not averages.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "This is obviously the slow part." | Intuition about hot spots is usually wrong. Profile before you decide. |
| "Adding a cache will fix it." | A cache hides the cost and adds invalidation bugs. Remove the cost first. |
| "It's faster on my laptop." | Laptop numbers with toy data don't predict production. Measure with realistic data and load. |

## Red Flags
- A profiler or load test was run while a tool detail it needs had no line in the topic file.
- Optimization changes with no before/after numbers.
- A new cache with no invalidation strategy.
- Code made more complex in a path the profiler never flagged.
- Capacity or load claims based on averages, a single request type, or an empty database.
