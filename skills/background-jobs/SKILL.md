---
name: background-jobs
description: "Builds background jobs, queue workers, and scheduled tasks that stay correct through duplicate delivery, crashes, and replays. Use when a request has to send an email or do other slow work, when writing or changing a worker, queue consumer, or cron job, when jobs run twice, get stuck, or disappear, or when the user asks to 'run this in the background', 'run this every night', or handle failed jobs."
---

# Background Jobs

## Goal
Make every accepted job either take effect exactly once or end up somewhere visible where it can be safely replayed, even when workers crash partway through.

## Why
Most queues can deliver a job more than once, and a worker can die at any line. Without a design for that, customers get charged twice, or work vanishes with no error for anyone to notice.

## Background Job Techniques
Assume every job can run twice, even at the same time, and that a worker can die at any line.

| Rule | What to do and why |
|---|---|
| Move every slow step the request names | Don't move only the easy one. If one has to stay in the request, say so and why, and build a sweep as part of the change that finds records where the call started but no result was saved, because a crash there leaves no job to retry. |
| Save the job in the same transaction as its data | This is an outbox. Enqueuing before commit can run a job for data that doesn't exist, and enqueuing after can lose it in a crash. If they can't share a transaction, run a sweep that finds missed work. |
| Give the work a stable key | Derive it from the business operation, not from the attempt, from a record that is already committed (a rolled-back ID can be reused for another customer). Enforce it with a unique constraint or conditional write, and pass the same key to the provider on every attempt. |
| Check the key's age before every call | Find out how long the provider remembers keys, and save when the first attempt started. A short retry schedule doesn't cover worker downtime or a later replay. |
| Never repeat a call blindly | If the provider has no keys, or the key may have expired, look up the earlier result first. If it can't be looked up, send the job to manual review, because a repeat could be a second charge. |
| Acknowledge only after the work is durably saved | Check the queue's defaults for when it acknowledges and redelivers an unfinished job. Keep that timeout longer than the job, or extend it while running. |
| Check the retry limit when a job is claimed | Don't check it only when the job raises an error, because a killed worker never reaches the error handler. |
| Add a growing delay between retries | Without backoff, a short outage uses up every attempt. |
| Keep every failed job where someone will see it | Move permanent failures and exhausted jobs to a dead-letter queue or failed state that alerts someone, with enough context to replay them after a fix, and add one if the queue has none. Store the job's ID as plain data in its own record, since a queue can reuse IDs. Never delete or acknowledge a failure with only a log line. |
| Test the failure paths | Run the same job twice, fail it between the side effect and the save, and exhaust two jobs in a row. |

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
- A charge or other call left in the request with no sweep, or a job enqueued inside a transaction that may still roll back, unless the queue shares that transaction.
- No retry limit, retries that all wait the same time, exhausted jobs that are deleted, or a dead-letter queue that nobody is alerted about.
