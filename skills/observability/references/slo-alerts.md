# SLO Alert Reference

How to alert on an SLO by how fast the error budget is being used, and what to look up for the monitoring system in use. The method and starting numbers come from Google's [SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/).

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/alerting.md` if it exists. Use its answers for the points below if it matches the monitoring system, and the installed version if it's self-hosted. A hosted service has no version, so recheck answers more than 90 days old. A current file is enough for writing or reviewing alerts, so don't recheck its confirmed rules. Open their sources again only before changing live paging, or when a rule is unclear or doesn't fit what you see.

**Before writing or changing an alert, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open the official documentation, and find the way it recommends now.
3. Add one line per point to `docs/topics/alerting.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the alert work when every point you picked has a line. In a read-only task, put the lines in your report instead.

Points to pick from:

- **Built-in SLO alerts:** whether the system has burn-rate alerts already. Prefer them to hand-written rules.
- **Two windows in one alert:** how to require both, and the longest window it can query.
- **Missing data:** what an alert does when there are no requests or the metric disappears.
- **Precomputed rates:** how to store them, so long windows don't make every check slow.
- **Suppression:** how to stop a page and a ticket from firing for the same problem.
- **Testing:** how to test alert rules without paging anyone.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version or date>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## The numbers

- **Error budget** = 1 − SLO. For 99.9%, it's 0.001.
- **Burn rate** = error rate ÷ error budget. At 1, the budget lasts exactly the SLO period.
- **Alert when** error rate > burn rate × error budget, in both the long and the short window.

Starting point for a 30-day SLO:

| Action | Long window | Short window | Burn rate | Budget used |
|---|---|---|---|---|
| Page | 1 hour | 5 minutes | 14.4 | 2% |
| Page | 6 hours | 30 minutes | 6 | 5% |
| Ticket | 3 days | 6 hours | 1 | 10% |

The long window shows the problem is significant. The short one, about 1/12 as long, shows it's still happening, so the alert clears within about that time after a fix.

For another SLO period, recalculate: burn rate = share of budget × period ÷ long window. For 28 days, 2% in 1 hour is 0.02 × 672 = 13.44.

Example for Prometheus, with a 99.9% SLO:

```yaml
groups:
  - name: checkout-slo
    rules:
      # Add the same rule for 5m, 30m, 6h and 3d.
      - record: job:slo_errors_per_request:ratio_rate1h
        expr: sum by (job) (rate(slo_errors_total[1h])) / sum by (job) (rate(slo_requests_total[1h]))
      - alert: CheckoutErrorBudgetFastBurn
        expr: |
          (job:slo_errors_per_request:ratio_rate1h{job="checkout"} > (14.4 * 0.001)
            and job:slo_errors_per_request:ratio_rate5m{job="checkout"} > (14.4 * 0.001))
          or
          (job:slo_errors_per_request:ratio_rate6h{job="checkout"} > (6 * 0.001)
            and job:slo_errors_per_request:ratio_rate30m{job="checkout"} > (6 * 0.001))
        labels: { severity: page }
        annotations: { runbook: "<runbook-url>" }
```

## Traps

- **The SLO is a product decision.** Ask the user for the target and period instead of inventing them.
- **Check that the alert can fire.** The highest possible burn rate is 1 ÷ error budget. For a 90% SLO that's 10, so a 14.4 alert never fires, even in a total outage. Lower the burn rate or change the window.
- **Low traffic makes single failures look like outages.** At 10 requests an hour, one failure is a 10% error rate, and pages at 99.9%. Add synthetic checks, group related services, or agree on a lower SLO.
- **Very high targets can't be defended by paging.** At 99.999%, a total outage uses the 30-day budget in 26 seconds. Reduce the damage with staged rollouts and automatic rollback.
- **Don't use a "for 1 hour" condition instead of windows.** It delays the page for a total outage, and resets whenever errors briefly stop.
- **Add up before dividing.** Sum errors and requests across instances, then divide. Averaging each instance's ratio gives a quiet instance as much weight as a busy one.
- **Measure latency SLOs as a ratio too:** the share of requests slower than the limit. Averaging percentiles gives a meaningless number.
- **Decide what counts as an error.** Client mistakes usually don't. Timeouts and requests that never reached the service do, so measure as close to the user as you can.
- **No data isn't good news.** If the service stops reporting, the ratio disappears and the alert stays quiet. Alert separately on missing metrics.

## Checks

- Work out by hand how long each alert takes to fire in a total outage: burn rate × error budget × long window. For the 1-hour page at 99.9%, it's about 52 seconds, plus collection delay.
- Test each rule with made-up data: a total outage, a slow burn, a short spike that shouldn't page, and no traffic.
