---
name: external-api-integration
description: "Builds integrations with third-party APIs that stay complete, authentic, and within limits. Use when syncing or importing data from a provider, when receiving or verifying webhooks, when a sync misses, duplicates, or loses records, when a provider's rate limits or pagination get in the way, or when the user asks to 'connect to' or 'sync with' an outside service."
---

# External API Integration

## Goal
Keep local data matching the provider's, with every record accounted for, even when a sync stops halfway, a webhook is forged or missed, or a quota runs out.

## Why
The provider controls the limits, the event order and the changes, and none of them show up in a small test account. Integrations that ignore this drop records silently, act on forged events, or start again from zero after every failure.

## Integration Techniques
Check the provider's documentation for the API version in use, because page order, limits and signature schemes all vary. State anything you couldn't verify.

| Rule | What to do and why |
|---|---|
| Read every page | Continue until the provider's own end signal. A short or empty page may not be the last. Prefer cursors, since page numbers skip records when data changes mid-sync. |
| Save progress with the data | Commit each page and its cursor in one transaction, so a crash resumes there. If the cursor can expire, have a fallback that doesn't lose records. |
| Make repeats harmless | Upsert on the provider's record ID, with a unique constraint that includes the connected account. |
| Leave no gap between syncs | Take the next 'updated since' value from the provider's timestamps or the time this run started, never the time it finished. Subtract a few minutes, because clocks differ and records can appear late. Move it forward only after the whole run succeeds. A resumed run keeps its original start time, or changes made before the crash are skipped. |
| Share the quota | Limits usually apply per account, so retrying in each worker separately isn't enough. Use a shared limiter, or a lock that makes a second worker wait or stop and frees itself if its holder dies. A saved 'run in progress' record isn't a lock, because a second worker resumes it too. Leave room for user-facing calls. On a rate-limit response, wait as long as the provider says, then resume from the saved cursor. |
| Verify webhooks before using them | Check the signature over the raw body with a constant-time comparison, and reject old timestamps if the scheme signs them. Parsing first can change the bytes. |
| Save the event, then acknowledge | Store it durably, reply quickly and process it afterwards. Skip an event ID only once its change was applied or found out of date. Keep one that couldn't be applied, such as for an unknown customer, as pending and retry it. |
| Don't trust event order | Fetch the current record or compare versions, so a late event can't overwrite newer data. |
| Reconcile on a schedule | Webhooks get missed, and 'updated since' queries often leave out deletions. Compare with the provider and repair differences. Build this with the sync, not as a suggested follow-up, or deleted records stay forever. |
| Bound every call | Set a timeout and limit retries. Repeat a write only with the provider's idempotency key, or after looking up whether the first one worked. |
| Test the failures | Cover a second page, a crash between pages, a rate-limit response, two workers on one account, and a duplicate, late and forged event. |

Example in Python:

```python
with account_lock(account_id):              # one worker per account
    # A resumed run keeps its original start time, saved before the first call.
    # since = start of the last complete run, minus 5 minutes
    run = state.unfinished_run(account_id) or state.start_run(account_id)
    while True:
        try:
            page = provider.list_orders(run.since, run.cursor, timeout=10)
        except CursorExpired:
            run.cursor = None               # same since, so nothing is lost
            continue
        with db.transaction():              # the data and the cursor commit together
            orders.upsert_all(account_id, page.items)
            state.save_cursor(run, page.next_cursor)
        if not page.has_more:               # the provider's signal, not the page size
            break
        run.cursor = page.next_cursor
    state.finish_run(run)                   # the next since comes from run.started_at
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It returned all the orders in testing." | The test account fits on one page. Production doesn't. |
| "This is a first pass, so I'll list the lock and deletions as gaps." | Missing them raises no error, so nobody comes back. Build them with the sync. |
| "The webhook URL is secret." | URLs leak through logs and dashboards. Only a verified signature shows who sent the event. |
| "Webhooks keep us in sync." | Deliveries fail and providers stop retrying. Without reconciliation, nobody notices the gap. |

## Red Flags
- A list call that reads only the first page, or a sync that restarts from the beginning after a failure.
- A webhook handler that parses or acts on the body before checking its signature.
- A cursor or sync time saved before the records it covers, or an event marked as handled when nothing was applied.
- No test for a second page, a crash between pages, a rate-limit response, two workers on one account, or a duplicate, late or forged event.
