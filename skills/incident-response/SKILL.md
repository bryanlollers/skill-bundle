---
name: incident-response
description: "Restores service during production incidents, keeps stakeholders informed, and produces blameless postmortems. Use when a service is down, degraded, or throwing errors in production, when an alert or page fires, when credentials leak or an intrusion is suspected, when the user says 'prod is broken', 'outage', or 'we're getting paged', or when writing an incident report or postmortem."
---

# Incident Response

## Goal
Restore service as fast as possible, keep stakeholders informed throughout, and capture what was learned so the same incident does not happen again.

## Why
During an outage every minute costs users and trust, and the urge to find the root cause can delay the rollback or failover that would fix things right away. A blameless postmortem turns a painful event into lasting fixes instead of finger-pointing.

## Incident Techniques
| Rule | What to do and why |
|---|---|
| Mitigate before finding the root cause | Roll back, fail over, turn off the feature flag or shed load. Start with what changed recently. If nothing has been tried after 15 minutes of investigating, pick the safest mitigation available and do it. |
| Check that the rollback is safe | Confirm quickly that the old version works with the current database schema, queued messages and configuration. If it doesn't, turn off the feature or fix forward. |
| Stop damage before restoring speed | If data is being corrupted, leaked or charged wrongly, stop the writes or the feature, even if that means more downtime. |
| Make one change at a time | Say what you expect, make it, and check the result. Get approval for anything destructive, such as deleting data or forcing a failover. |
| Save evidence before it's lost | Capture logs, metrics and the state of a failing instance before restarting it, if that doesn't delay the fix. |
| Name one person in charge | They decide and assign. Someone else can post updates at a fixed interval, even if there's no news. |
| Keep a timestamped timeline | Record actions and observations as you go. The postmortem depends on it. |
| Confirm recovery | Check a real user journey and the original signal, and watch long enough to see it hold. Then find and repair what the incident left behind, such as lost jobs or wrong records. |

If an intrusion or leak is suspected, bring in the security and privacy owners at once, since legal reporting deadlines may already be running. Isolate affected machines rather than wiping them, and preserve logs. Revoke and rotate every credential that was exposed, end active sessions, and check what each was used for. Rolling back doesn't remove an attacker.

In the postmortem, fix systems and processes, not people. Never name anyone as the cause, and give every action item an owner and a due date. When writing it, after service is restored, see [Postmortem](references/postmortem.md) for a template.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Let's find the root cause before rolling back." | Users are hurting while you investigate. Roll back first, then investigate safely. |
| "No update until we know more." | Silence makes stakeholders assume the worst and interrupt responders. Post "still investigating" on schedule. |
| "Rolling back is always safe." | Not after a schema or data change the old version can't read. Check first, or a partial outage becomes a full one. |
| "It was human error." | People make errors in systems that let them. Ask what made the error possible and easy. |

## Red Flags
- More than 15 minutes of debugging in production with no mitigation attempted, or no one clearly in charge.
- An incident called resolved because the deploy finished, with no check that users recovered.
- A leaked credential removed from the code but not revoked.
- A postmortem that names a person as the cause, or action items with no owner or due date.
