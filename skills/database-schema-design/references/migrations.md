# Migration Safety Reference

Rules that hold for most relational databases, and what to look up for the one in use. Locking differs by engine and version, so never assume a change is safe because it was safe somewhere else.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/database-migrations.md` if it exists. Use its answers for the points below if it matches the engine and exact version in production. A matching file is enough for writing or reviewing a migration, so don't recheck its confirmed rules. Open their sources again only before running the migration against production, or when a rule is unclear or doesn't fit what you see.

**Before writing a migration, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open that version's official documentation, and find the way it recommends now.
3. Add one line per point to `docs/topics/database-migrations.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the migration when every point you picked has a line. In a read-only task, put the lines in your report instead.

Points to pick from:

- **The lock each statement takes,** and whether it blocks reads, writes or both.
- **Whether it rewrites or scans the table.** Common surprises are type changes, defaults, generated columns and `NOT NULL`.
- **The online option,** such as building an index without blocking writes, and its limits. It may not work inside a transaction or on partitioned tables.
- **Adding a constraint without a long lock,** for example adding it unvalidated and validating it later. Check whether existing rows are really validated.
- **Whether schema changes can be rolled back.** Some engines commit each statement at once.
- **How to limit the lock wait,** and the default. Some defaults are effectively forever.
- **What a failed online change leaves behind,** such as an invalid index that has to be dropped.

Managed and compatible databases can differ from the original engine, so use the provider's documentation for those.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Lasting rules

- **A fast change can still cause an outage.** While it waits for its lock behind a long query, later queries can queue behind it. Set a short lock timeout and retry.
- **Ask for the online method explicitly** when the engine lets you, so the statement fails instead of silently falling back to a blocking one.
- **Don't use "if not exists" on an online index build.** After a failed build, the rerun can find the broken index, skip the work and report success. Let the rerun fail, or check that the index is valid before marking the migration as done.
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
- To make a column required, set the default, backfill, add the check, then validate it. If the check comes before the backfill, any update to a row that isn't filled in yet can fail, even one that doesn't touch the column. If validation finds rows that were missed, backfill those and validate again.
- Make it safe to stop and restart, and pause between batches when load or replica lag grows.

## Checking queries

Some forms of `EXPLAIN` run the statement for real, including writes. Check which before using one on production.
