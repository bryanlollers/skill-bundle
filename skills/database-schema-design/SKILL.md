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
- Before writing or reviewing a migration, read [references/migrations.md](references/migrations.md), and complete its lookup step: every detail the task needs gets a line in `docs/topics/database-migrations.md` before you write the migration. A change that's instant in one can block writes in another.
- Make schema changes backward compatible: expand, migrate the data, then contract. Old and new code must both run during a deploy.
- Never edit a migration that has already run in any shared environment. Add a new one.
- Check new indexes with EXPLAIN, and test migrations on production-sized data. Locks on large tables cause outages.

Renaming a column without downtime (PostgreSQL):

```sql
-- 1. Expand: add the new column. Deploy code that writes to both.
ALTER TABLE users ADD COLUMN full_name text;

-- 2. Migrate: backfill in batches to avoid long locks.
UPDATE users SET full_name = name
WHERE id IN (SELECT id FROM users WHERE full_name IS NULL AND name IS NOT NULL LIMIT 10000);

-- 3. Switch reads to full_name. Deploy.
-- 4. Contract: once no code reads the old column, drop it.
ALTER TABLE users DROP COLUMN name;

-- Build indexes on large tables without blocking writes:
CREATE INDEX CONCURRENTLY idx_orders_created_at ON orders (created_at);
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's just a column rename." | A direct rename breaks every running instance of the old code during a deploy. |
| "The table is small enough." | Tables grow. A migration that's instant in staging can lock production for minutes. |
| "We'll add the constraints later." | Bad data gets in immediately, and cleaning it up later is far harder than preventing it. |

## Red Flags
- A migration was written while a database detail it needs had no line in the topic file.
- `ALTER TABLE ... RENAME` or `DROP COLUMN` in the same deploy as the code change.
- An index created without `CONCURRENTLY` (or your database's equivalent) on a large table.
- An edit to a migration file that has already been applied.
