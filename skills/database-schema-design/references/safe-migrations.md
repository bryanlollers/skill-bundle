# Safe Migrations

Detailed rollout for changing a live column, such as a rename, type change or split, while old and new application versions run side by side. The SQL is illustrative. Adapt it to your database and migration tool.

## Rolling out a column rename

Each row ships separately. Move on only when its condition holds.

| Stage | Change | Move on when |
|---|---|---|
| Expand | Add the new column as nullable. Existing code ignores it. | The migration has run everywhere |
| Write both | Deploy code that writes both columns and still reads the old one. | No instance or job that writes only the old column is running |
| Backfill | Copy old values to the new column in batches. | No rows differ between the two columns |
| Switch reads | Deploy code that reads the new column and still writes both. | It has run long enough that you won't roll back to reading the old column |
| Stop old writes | If the old column is required, drop that requirement first. Then deploy code that no longer uses the column. | Nothing reads or writes it, including jobs, reports, views and triggers |
| Contract | Drop the old column. | Done |

```sql
-- Expand: use the old column's type
ALTER TABLE users ADD COLUMN full_name VARCHAR(255);

-- Backfill: repeat for each key range, committing after each one
UPDATE users SET full_name = name
WHERE id > :last_id AND id <= :batch_end
  AND full_name IS NULL AND name IS NOT NULL;

-- Contract, in a later deploy
ALTER TABLE users DROP COLUMN name;
```

## Traps

- **Backfilling too early.** An old instance can still write only the old column, leaving rows that are missing or out of date. Start after the last one is gone.
- **One large update.** It can hold locks on every changed row until it commits. If the migration tool wraps each file in a transaction, a loop inside it doesn't help: run the backfill as a separate script or job.
- **Batches that can't resume.** Walk the primary key and record the last finished range, so a stopped backfill can continue. Pause between batches if replicas fall behind.
- **Requiring the new column too early.** Add its constraints after the backfill, or writes from older code will fail. Checking existing rows can lock or scan the whole table, so see whether the database can add the constraint first and validate it later. Use a separate transaction for each: if both share one, the strong lock from adding it is held for the whole scan. With a tool that wraps each file in a transaction, that means separate files.
- **Leftovers from a failed online index build.** Some databases keep an unusable index under the same name. Check the index is valid before relying on it or retrying.

## Stack-specific considerations

Look into only the questions the planned operation raises, using the official documentation for the deployed version.

- **Version:** take it from the deployment definition or the running database. A local setup, a client library version or project notes may differ. If the sources disagree and you can't settle it, say so and qualify any claim about locks or rollback.
- **Locks:** if writes must continue, which locks does the operation take, for how long, and does it rewrite the table? Can it be given a lock timeout, so it fails instead of queuing other traffic behind it?
- **Transactions:** does the migration tool wrap each file in a transaction, and can that be turned off for operations that can't run inside one? If the rollout depends on undoing a failed migration, can this operation be rolled back at all?

An earlier migration that used the same operation doesn't prove it is safe on this table or version.

## Rolling back

Until old writes stop, the old column is current and the application can go back a version. After that, going back needs a reverse backfill. Dropping the column can't be undone without a backup, so make it a separate, final deploy.
