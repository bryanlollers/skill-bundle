---
name: data-migration
description: "Moves existing records from one system or data store to another, with proof that the destination is complete and correct before it takes over. Use when copying records into a different system or database, when the source still accepts edits during the move, when migrated records are missing, duplicated, or different, when deciding whether it's safe to switch, or when the user asks to 'move our customers to the new system' or 'migrate the data'."
---

# Data Migration

## Goal
Move every record to the destination exactly once, prove that the values and relationships match, and switch over without losing any write made before or after.

## Why
A copy can finish without errors and still be wrong: records get rejected, edited after they were copied, or linked to the wrong parent. If that surfaces after the switch, both systems hold data the other lacks, and going back loses work.

## Data Migration Patterns

| Rule | What to do and why |
|---|---|
| Name one source of truth for each stage | Only one system accepts writes for a record at a time. Don't have the application write to both independently, because one write can fail and leave them disagreeing. |
| Map identities durably | Store each source ID with its destination ID under a unique constraint. Load parents before children, and translate every foreign key through the map. |
| Write down each transformation | Cover types, time zones, empty values, defaults and merged duplicates. Ask the data's owner when two source values could mean the same thing, and don't guess. |
| Account for every record | Source records = migrated + merged + excluded on purpose + rejected. Save each rejected record's ID and reason, and hold back its children until it is fixed. |
| Make batches repeatable | Upsert through the identity map, and commit the batch, its map entries and its checkpoint together. If the checkpoint is in another store, save it only after the batch commits, so a crash repeats work instead of skipping it. |
| Catch edits and deletions made during the copy | Start capturing changes before the first batch. Apply them by source version, so a late batch can't overwrite a newer value. An 'updated at' column misses deletions and any writer that doesn't set it, so check both. If changes can't be captured, pause writes for the final copy. |
| Reconcile values, not only counts | Compare each record's mapped fields, or a checksum of them, in both directions. Check relationships and business totals too. Equal counts hide stale values. If a full comparison isn't feasible, compare a stated sample and report the rest as unverified. |
| Rehearse on a realistic copy | Time it, interrupt a batch and resume it. Turn off emails, charges and other side effects in the destination. |
| Set cutover conditions in advance | Pause the cutover while there is any unexplained mismatch, unresolved rejection or unapplied change. Stop source writes, apply the last changes and reconcile again before switching. Get approval for the production switch. |
| Keep writes made after the switch | Before switching, have a tested way to copy new destination writes back to the source, or to replay them. Name the point after which going back is no longer possible. |
| Keep the source until the result is accepted | Make it read-only and give it a removal date and owner. Don't delete it as part of the cutover. |

Record the result of each reconciliation:

```
Source records:  120,000 at change position 88412
Migrated:        119,950   Merged: 30   Excluded: 12   Rejected: 8
Value mismatch:  3 (edited after copy, not yet applied)
Broken links:    0
Cutover:         paused: 8 rejections and 3 mismatches to resolve
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The row counts match." | A record edited after it was copied still counts as one row. Only comparing values finds it. |
| "We'll rerun it if something fails." | Without an identity map and upserts, a rerun creates duplicates. |
| "We can switch back to the old system." | Only if it has the writes made since the switch. |

## Red Flags
- A cutover check that compares only counts, or that runs while the source still accepts writes.
- A batch that inserts with no stable source ID, or a checkpoint saved before its data.
- Rejected records that appear only in a log, or whose children were loaded without them.
- A way back that doesn't say what happens to data written after the switch.
