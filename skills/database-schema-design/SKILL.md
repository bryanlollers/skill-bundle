---
name: database-schema-design
description: "Designs relational schemas, indexes, and safe migrations that fit how the data is accessed. Use when adding new tables or entities, when queries are slow or data integrity problems appear, when writing or reviewing a database migration, or when correcting or deleting production data with a one-off script."
---

# Database Schema Design

## Goal
Create a schema that keeps data correct, supports the application's queries efficiently, and can change through safe migrations.

## Why
Schema mistakes spread to every layer and are painful to fix once there's production data. Good constraints and indexes prevent corrupt data and slow queries.

## Safe Migration Patterns
| Rule | What to do and why |
|---|---|
| Keep schema changes backward compatible | Expand, migrate the data, then contract. Old and new code must both run during a deploy. |
| Never edit a migration that has run in a shared environment | Add a new one. |
| Backfill in batches | Commit after each one, to avoid long locks on large tables. |
| Build indexes on large tables online | Use the database's online option, such as `CREATE INDEX CONCURRENTLY` in PostgreSQL. |
| Check that a new index is valid | A failed online build can leave an unusable one, which 'if not exists' hides. |
| Never put a brief strong lock and a long scan in one transaction | A lock lasts until its transaction ends. Add an unvalidated constraint in one migration and validate it in the next. |
| Prove there's a way back before destroying data | Before a drop, truncate, lossy type change or bulk update or delete, confirm a recent backup that has been restored successfully, or copy the affected rows. A down migration recreates a dropped column empty. Say which step can't be undone. |
| Preview a bulk change | Run its exact `WHERE` as a `SELECT` first, and check the count and a sample. In the change itself, compare the affected row count with the expected one, and roll back if they differ. |
| Treat a one-off data fix like a migration | Script it, have it reviewed, make it safe to rerun, and try it on a copy first. Check for triggers, cascades and replicas that spread the change. |
| Get approval for destructive production changes | Show the target environment, the row count and the way back. Never run one on your own judgment. |
| Test before release | Check new indexes with EXPLAIN, and run migrations on production-sized data. |
| Answer for the deployed database version | Features, locking and rollback depend on it. Look it up in the project's deployment files, not the local setup. State any conflict or anything you couldn't verify. |

Only for a rename, type change or backfill of a column already in use, see [Safe migrations](references/safe-migrations.md). New tables and indexes don't need it.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's just a column rename." | A direct rename breaks every running instance of the old code during a deploy. |
| "The table is small enough." | Tables grow. A migration that's instant in staging can lock production for minutes. |
| "We have backups." | Until one has been restored, that's a hope. Restoring also loses everything written since. |
| "We'll add the constraints later." | Bad data gets in immediately, and cleaning it up later is far harder than preventing it. |

## Red Flags
- `ALTER TABLE ... RENAME` or `DROP COLUMN` in the same deploy as the code change.
- An index created without `CONCURRENTLY` (or your database's equivalent) on a large table.
- An edit to a migration file that has already been applied.
- A bulk `UPDATE`, `DELETE` or `DROP` with no row count, no way back, or no confirmed target environment.
