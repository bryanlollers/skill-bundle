---
name: observability
description: "Instruments services with structured logs, metrics, traces, and actionable alerts so their production behavior can be understood. Use when adding logging, metrics, or tracing (OpenTelemetry, Prometheus, Grafana, Datadog), when defining SLOs or alerts, when alerts are noisy or missing, or when the user says 'we can't tell what's happening in prod'."
---

# Observability

## Goal
Make every production service answer "is it healthy, and if not, why?" through consistent logs, metrics, traces, and alerts tied to user-facing SLOs.

## Why
Without good telemetry, incidents are found by users and debugged by guesswork. Structured, correlated signals cut time-to-detect and time-to-resolve, and alerting on symptoms instead of every cause keeps on-call engineers from tuning out the noise.

## Observability Techniques
- Define an SLO as a user-facing measure, a target and a time window, such as 99.9% of checkouts succeeding over 30 days. The service owner sets the target. If nobody has, propose one from current performance. Mark every target or alert threshold you chose as unconfirmed, both where it is defined and in your reply.
- Alert on symptoms users feel, such as error rate and latency against the SLO, not on every possible cause. Base each alert on a signal that is already recorded, or add the missing one in the same change. If you can't, tell the user that the alert can't fire yet. Give every alert a clear action, and fix or delete one that fires without needing any.
- Never log secrets or personal data.
- Use the project's existing logger, metric names and trace propagation. Check what its instrumentation already records before adding more, since duplicates distort counts.
- Log structured events with a correlation ID so a single request can be traced across services. If the project has none, create one where the request or job starts, and pass it to every log line and job it leads to. If you can't change that entry point, accept the ID as an input and say what still has to supply it:

```json
{"ts":"2026-12-23T10:15:02Z","level":"error","service":"checkout","trace_id":"4bf92f35","event":"payment_failed","order_id":"ord_123","provider":"stripe","latency_ms":2310}
```

## Red Flags
- Alerts that fire often and are routinely ignored.
- Log lines built by string formatting, with no fields to filter on.
- Errors logged without a trace or request ID.
