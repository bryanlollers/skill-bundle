---
name: database-schema-design
description: "Designs relational schemas, indexes, and safe migrations that fit how the data is accessed. Use when adding new tables or entities, when queries are slow or data integrity problems appear, or when writing or reviewing a database migration."
---

# Database Schema Design

## Goal
Create a schema that keeps data correct, supports the application's queries efficiently, and can change through safe migrations.

## Why
Schema mistakes spread to every layer and are painful to fix once there's production data. Good constraints and indexes prevent corrupt data and slow queries.

## Safe Migration Patterns
- Make schema changes backward compatible: expand, migrate the data, then contract. Old and new code must both run during a deploy. Never edit a migration that has already run in any shared environment. Add a new one.
- Avoid long locks on large tables. Backfill in batches, committing after each one, and build indexes with the database's online option, such as `CREATE INDEX CONCURRENTLY` in PostgreSQL. Then check that the index is valid: a failed build can leave an unusable one, which 'if not exists' hides.
- A lock lasts until its transaction ends. Never put a brief strong lock and a long scan in one transaction: add an unvalidated constraint in one migration and validate it in the next.
- Check new indexes with EXPLAIN, and test migrations on production-sized data.
- Supported features, locking and rollback depend on the deployed database version. Look it up in the project's deployment files, not the local setup, and answer for that version. State any conflict or anything you couldn't verify.
- Only for a rename, type change or backfill of a column already in use, see [Safe migrations](references/safe-migrations.md). New tables and indexes don't need it.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's just a column rename." | A direct rename breaks every running instance of the old code during a deploy. |
| "The table is small enough." | Tables grow. A migration that's instant in staging can lock production for minutes. |
| "We'll add the constraints later." | Bad data gets in immediately, and cleaning it up later is far harder than preventing it. |

## Red Flags
- `ALTER TABLE ... RENAME` or `DROP COLUMN` in the same deploy as the code change.
- An index created without `CONCURRENTLY` (or your database's equivalent) on a large table.
- An edit to a migration file that has already been applied.
