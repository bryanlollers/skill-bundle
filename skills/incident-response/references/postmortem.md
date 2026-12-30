# Postmortem

Template and guidance for the write-up after service is restored.

```markdown
# Postmortem: <title> (<date>)
**Impact:** who was affected, how, and for how long
**Detection:** how we found out, and how long that took
**Timeline:** timestamped events, from first signal to resolution
**Root cause:** the technical and process conditions that allowed it
**What went well / what didn't**
**Action items:** owner, due date, and the ticket for each
```

## Filling it in

- **Impact:** use numbers, such as failed requests, affected users and minutes. Mark estimates as estimates.
- **Timeline:** use one time zone, and take times from logs, alerts and chat rather than memory. Include when the cause was introduced, not only when it was noticed.
- **Root cause:** there is often more than one condition. Ask why the problem was possible, why it wasn't caught earlier, and why recovery took as long as it did. If something is still unknown, say so.
- **People:** write roles, such as "the on-call engineer", not names. Action item owners are the exception.
- **Action items:** prefer changes to the system, such as a check, a limit or an automatic rollback, over "be more careful" or "add training". Include at least one that would prevent a repeat, or detect or limit it sooner.
