---
name: database-schema-design
description: "Designs relational schemas, indexes, and safe migrations, and improves the queries that use them. Use when adding or changing tables, when a database query is slow or data integrity breaks, when writing or reviewing a migration, when correcting or deleting production data, or when the user asks to 'optimize this query', 'add an index', or whether their database version supports a feature."
---

# Database Schema Design

## Goal
Create a schema that keeps data correct, supports the application's queries efficiently, and can change through safe migrations.

## Why
Schema mistakes spread to every layer and are painful to fix once there's production data. Good constraints and indexes prevent corrupt data and slow queries.

## Schema Design Patterns
| Rule | What to do and why |
|---|---|
| Enforce rules in the schema | Give each table a primary key, and add foreign key, unique, not-null and check constraints from the start. Application checks alone let bad data in. Before adding one to existing data, find the rows that break it and ask how to correct them. |
| Design for the real queries | Normalize first, and duplicate data only for a measured need. Index the columns the queries filter, join and sort on. For a slow query, read its plan before adding an index, since each index slows writes. |
| Keep schema changes backward compatible | Expand, migrate the data, then contract. Old and new code must both run during a deploy. If the database can't change a column's type in place, add a new column instead of rebuilding a table that is in use. |
| Never edit a migration that has run in a shared environment | Add a new one. |
| Backfill in batches | Commit after each one, to avoid long locks on large tables. |
| Build indexes on large tables online | Use the database's online option, such as `CREATE INDEX CONCURRENTLY` in PostgreSQL. |
| Check that a new index is valid | A failed online build can leave an unusable one, which 'if not exists' hides. |
| Never put a brief strong lock and a long scan in one transaction | A lock lasts until its transaction ends. Add an unvalidated constraint in one migration and validate it in the next. |
| Prove there's a way back before destroying data | Before a drop, truncate, lossy type change or bulk update or delete, confirm a recent backup that has been restored successfully, or copy the affected rows. A down migration recreates a dropped column empty. Say which step can't be undone. |
| Preview a bulk change | Run its exact `WHERE` as a `SELECT` first, and check the count and a sample. In the change itself, compare the affected row count with the expected one, and roll back if they differ. |
| Treat a one-off data fix like a migration | Script it, have it reviewed, make it safe to rerun, and try it on a copy first. Check for triggers, cascades and replicas that spread the change. |
| Get approval for destructive production changes | These include changing the type of a column in use, renaming it, and rebuilding its table, even when no data is lost and there is a backup. Being asked for the change isn't approval to run it. Prepare it, rehearse it on a copy, show the target environment, the row count, the code you couldn't check and the way back, then stop and wait for a yes. |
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
- `ALTER TABLE ... RENAME`, `DROP COLUMN` or a table rebuild in the same deploy as the code change, or run in production without approval.
- An index created without `CONCURRENTLY` (or your database's equivalent) on a large table.
- An edit to a migration file that has already been applied.
- A bulk `UPDATE`, `DELETE` or `DROP` with no row count, no way back, or no confirmed target environment.
