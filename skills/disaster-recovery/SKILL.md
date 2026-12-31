---
name: disaster-recovery
description: "Plans and proves recovery from losing a database, region, account, or other critical system. Use when setting up or reviewing backups, when planning failover or a restore drill, when asking whether data could be recovered after deletion, corruption, or ransomware, or when the user mentions RPO, RTO, point-in-time recovery, business continuity, or 'what if we lose the database'."
---

# Disaster Recovery

## Goal
Agree how much downtime and data loss is acceptable for each critical system, and show with a measured restore drill that recovery stays within both limits.

## Why
Backups fail quietly: they stop running, miss a store, or can't be decrypted. Without a drill, the team finds out during the disaster, when the original data is already gone.

## Recovery Techniques

| Rule | What to do and why |
|---|---|
| Set two limits per system | Maximum downtime (RTO) and maximum data loss (RPO), in time. The business owner decides them. If nobody has, put proposed numbers in the answer, with what they would cost, and mark them as unconfirmed. Compare them with what the current setup can achieve. |
| Name the disasters covered | Hardware loss, accidental deletion, corruption, a lost region and a compromised account need different defenses. Answer for each one separately, because a setup can survive one and not another. |
| Use replicas for failover, not as backups | Promoting a healthy replica is usually the fastest recovery when only the primary is lost. Check its lag, since unreplicated writes are lost. It also copies a bad delete within seconds, so keep point-in-time history that goes back further than corruption takes to notice. |
| Keep copies out of reach | Store one where production credentials can't delete or change it, ideally in a separate account and region. |
| Cover everything recovery needs | Include file storage, configuration, secrets, infrastructure definitions and DNS access. Keep encryption keys recoverable, but separate from the backups. |
| Recover in dependency order | Put each step after everything it needs: usually access and keys, then infrastructure, data, the app, and traffic last. Say what each step waits for. Never start the app until its data is restored and checked, or it runs against missing records. |
| Time every step | Put a time beside each step, marked as measured or estimated. Add up the steps that can't overlap, and compare the total with the downtime limit and any fixed deadline, such as an opening time. State the latest failure time that still meets the deadline. |
| Drill in isolation | Restore to a new environment that can't reach production. Turn off scheduled jobs, emails, payments and webhooks before starting the app, or restored data can trigger real ones. Never restore over the original. |
| Measure both limits | Downtime runs from the simulated loss until the service works, including detection, access and decisions. Data loss is the gap between the loss and the newest recovered record. |
| Check the data, not the exit code | Compare counts and recent records, check that stores agree with each other, and run a critical user journey. |
| Plan the switch and what follows | Stop the old primary from taking writes before promoting another. Then reconcile with outside providers and reapply privacy deletions made since the backup. |
| Keep it working | Alert on the age of the newest usable backup. Repeat the drill on a schedule and after major changes. Keep the runbook where the disaster can't take it down. |

Get approval before running a drill that costs money or touches production. Protect the restored copy like production data, and delete it afterwards.

Record each drill:

```
Scenario:   primary database lost at 10:00
Downtime:   target 1 h     measured 2 h 40 min   MISSED
Data loss:  target 5 min   measured 4 min        met
Verified:   row counts, latest orders, sign-in and checkout
Gaps:       waited 70 min for access to the key; owner and due date
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The provider handles backups." | Check the retention, the scope, and whether deleting the database or account deletes them too. |
| "The backup job is green." | That shows a file was written, not that it can be restored in time. |
| "We have a standby in another zone." | It protects against losing hardware, not against a bad delete or a stolen credential. |

## Red Flags
- A claim that data is recoverable with no dated restore result. Until a drill, the answer is "unproven".
- Backups that the production account can delete, a key stored only in the system it protects, or a drill that can reach production.
- An answer about recovery with no downtime and data loss numbers, or one verdict for every kind of disaster.
- Targets with no owner, or never compared with a measured result.
