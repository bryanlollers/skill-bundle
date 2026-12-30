---
name: background-jobs
description: "Builds background jobs, queue workers, and scheduled tasks that stay correct through duplicate delivery, crashes, and replays. Use when moving slow work out of a request, when writing or changing a worker, consumer, or cron job, when jobs run twice, get stuck, or disappear, or when the user mentions queues, dead-letter queues, Celery, Sidekiq, BullMQ, or SQS."
---

# Background Jobs

## Goal
Make every accepted job either take effect exactly once or end up somewhere visible where it can be safely replayed, even when workers crash partway through.

## Why
Most queues can deliver a job more than once, and a worker can die at any line. Without a design for that, customers get charged twice, or work vanishes with no error for anyone to notice.

## Background Job Techniques
- Assume every job can run twice, even at the same time. Give the work a stable key derived from the business operation, not from the attempt, and enforce it with a unique constraint or conditional write.
- Plan for a crash after an external side effect but before it is recorded. Commit the record that the idempotency key comes from before calling the provider, because a rolled-back ID can be reused for a different customer. Pass the same key on every attempt. If the provider has no such keys, or they may have expired before a replay, look up the earlier result first. If neither is possible, stop for manual review instead of repeating it blindly.
- Move every slow step the request names, not only the easy one. If one has to stay in the request, say so and why. Don't lose jobs between the database and the queue. Enqueuing before commit can run a job for data that doesn't exist, and enqueuing after can lose it in a crash. Write the job in the same transaction (an outbox), or run a sweep that finds missed work.
- Acknowledge only after the work is durably saved. Check the queue's defaults for when it acknowledges and when it redelivers an unfinished job, and keep that timeout longer than the job or extend it while running.
- Limit retries, with backoff. Move permanent failures and exhausted jobs to a dead-letter queue or failed state that alerts someone, with enough context to replay them after a fix. Never delete or acknowledge one with only a log line. If the queue has no failed state, add one.

Example in Python:

```python
def charge_invoice(invoice_id):
    invoice = invoices.get(invoice_id)
    if invoice.paid:
        return
    charge = payments.charge(invoice.total, idempotency_key=f"invoice-{invoice.id}")
    # A crash here is safe while the key is valid: the retry gets the same charge back.
    invoices.mark_paid(invoice.id, charge.id)
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The queue guarantees exactly-once." | That covers delivery within the queue, not the email or charge your code makes before it crashes. |
| "We check whether it's done first." | Two copies can both pass the check, and a crash can come before 'done' is saved. |
| "Failed jobs just retry." | A job that can never succeed retries forever or is dropped, and nobody finds out. |

## Red Flags
- An idempotency key generated inside the job, so each attempt gets a new one, or built from a record that isn't committed yet.
- A job enqueued inside a transaction that may still roll back, unless the queue shares that transaction.
- No retry limit, exhausted jobs that are deleted, or a dead-letter queue that nobody is alerted about.
- No test that runs the same job twice or fails it between the side effect and the save.
