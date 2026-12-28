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
- Before writing or reviewing SLO alerts, read [references/slo-alerts.md](references/slo-alerts.md) for burn-rate thresholds, and complete its lookup step: every detail the task needs gets a line in `docs/topics/alerting.md` before you write alerts.
- Alert on symptoms users feel, such as error rate and latency against the SLO, not on every possible cause.
- Give every alert a clear action. If no one needs to act, it isn't an alert.
- Never log secrets or personal data.
- Log structured events with a correlation ID so a single request can be traced across services:

```json
{"ts":"2026-12-23T10:15:02Z","level":"error","service":"checkout","trace_id":"4bf92f35","event":"payment_failed","order_id":"ord_123","provider":"stripe","latency_ms":2310}
```

## Red Flags
- An SLO alert was written while a monitoring system detail it needs had no line in the topic file.
- Alerts that fire often and are routinely ignored.
- Log lines built by string formatting, with no fields to filter on.
- Errors logged without a trace or request ID.
