# Migration Safety Reference

Rules that hold for most relational databases, and what to look up for the one in use. Locking differs by engine and version, so never assume a change is safe because it was safe somewhere else.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/database-migrations.md` if it exists. Use its answers for the points below if it matches the engine and exact version in production. A matching file is enough for writing or reviewing a migration, so don't recheck its confirmed rules. Open their sources again only before running the migration against production, or when a rule is unclear or doesn't fit what you see. For anything missing or out of date, search that version's official documentation:

- **The lock each statement takes,** and whether it blocks reads, writes or both.
- **Whether it rewrites or scans the table.** Common surprises are type changes, defaults, generated columns and `NOT NULL`.
- **The online option,** such as building an index without blocking writes, and its limits. It may not work inside a transaction or on partitioned tables.
- **Adding a constraint without a long lock,** for example adding it unvalidated and validating it later. Check whether existing rows are really validated.
- **Whether schema changes can be rolled back.** Some engines commit each statement at once.
- **How to limit the lock wait,** and the default. Some defaults are effectively forever.
- **What a failed online change leaves behind,** such as an invalid index that has to be dropped.

Managed and compatible databases can differ from the original engine, so use the provider's documentation for those.

Save what you confirm to `docs/topics/database-migrations.md` in the project, creating it if needed (you don't have to ask first), so the next session doesn't repeat the search. Record the technology and version, the date checked, and an official docs link for each rule. List what you couldn't confirm separately, and tell the user about it.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data. If the task is read-only, such as a review, report the findings instead of writing the file.

## Lasting rules

- **A fast change can still cause an outage.** While it waits for its lock behind a long query, later queries can queue behind it. Set a short lock timeout and retry.
- **Ask for the online method explicitly** when the engine lets you, so the statement fails instead of silently falling back to a blocking one.
- **One lock-taking change per migration.** Never put a backfill in the same transaction as a schema change.
- **Check for bad rows first.** Look for nulls, duplicates and orphans before adding a constraint.
- **Index foreign key columns.** Not every engine does it for you, and without one, deletes on the parent can scan the child table.
- **Changing a column's type** is safest as a new column: write to both, backfill, switch reads, then drop the old one.
- **Watch the replicas.** A long change or a fast backfill can leave them far behind.

## Backfills

Walk the primary key in ranges, and commit after each batch:

```sql
UPDATE users SET full_name = name
WHERE id > :last_id AND id <= :last_id + 5000
  AND full_name IS NULL;
```

- Make new code write both columns before the backfill starts, or rows written during it are missed.
- Make it safe to stop and restart, and pause between batches when load or replica lag grows.

## Checking queries

Some forms of `EXPLAIN` run the statement for real, including writes. Check which before using one on production.
