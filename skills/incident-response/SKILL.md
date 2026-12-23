---
name: incident-response
description: "Restores service during production incidents, keeps stakeholders informed, and produces blameless postmortems. Use when a service is down, degraded, or throwing errors in production, when an alert or page fires, when the user says 'prod is broken', 'outage', or 'we're getting paged', or when writing an incident report or postmortem."
---

# Incident Response

## Goal
Restore service as fast as possible, keep stakeholders informed throughout, and capture what was learned so the same incident does not happen again.

## Why
During an outage every minute costs users and trust, and the urge to find the root cause can delay the rollback or failover that would fix things right away. A blameless postmortem turns a painful event into lasting fixes instead of finger-pointing.

## Incident Techniques
- Mitigate first: roll back, fail over, or turn off the feature flag before looking for the root cause.
- Keep a timestamped timeline of actions and observations as you go. The postmortem depends on it.
- Post status updates at a fixed interval, even if there's no news.
- In the postmortem, fix systems and processes, not people. Never name anyone as the cause.

Postmortem template:

```markdown
# Postmortem: <title> (<date>)
**Impact:** who was affected, how, and for how long
**Detection:** how we found out, and how long that took
**Timeline:** timestamped events, from first signal to resolution
**Root cause:** the technical and process conditions that allowed it
**What went well / what didn't**
**Action items:** owner, due date, and the ticket for each
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Let's find the root cause before rolling back." | Users are hurting while you investigate. Roll back first, then investigate safely. |
| "No update until we know more." | Silence makes stakeholders assume the worst and interrupt responders. Post "still investigating" on schedule. |
| "It was human error." | People make errors in systems that let them. Ask what made the error possible and easy. |

## Red Flags
- More than 15 minutes of debugging in production with no mitigation attempted.
- No one is clearly in charge of the incident.
- The postmortem names a person as the cause.
- Action items have no owner or due date.
