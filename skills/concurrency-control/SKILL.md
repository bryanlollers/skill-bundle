---
name: concurrency-control
description: "Protects data and business rules when several requests, processes, or threads act on the same state at once. Use when users can compete for limited stock, seats, or balances, when code reads a value and then writes based on it, when choosing locks or isolation levels, or when the user mentions race conditions, double booking, overselling, lost updates, deadlocks, or optimistic locking."
---

# Concurrency Control

## Goal
Keep each business rule true however operations overlap, enforce it where all writers must pass, and prove it with a test that makes them overlap.

## Why
Code that checks and then writes works in every single-user test and fails under real traffic. The result is oversold stock, lost edits or double spending, which is hard to reproduce and expensive to put right.

## Concurrency Techniques
- State the rule that must hold, then find every path that writes to that state, including jobs and admin tools. One unprotected writer breaks it.
- Make the check and the write one atomic step in the shared store: a unique constraint, a conditional update, or a lock taken before the read. An in-process lock doesn't cover other instances.
- A transaction alone doesn't prevent races. Check the isolation level in use and what it guarantees in the deployed database. Where it can abort a conflicting transaction, retry the whole transaction, including its reads, with a limit.
- For a rule that spans rows, such as a total or a limit, updating separate rows doesn't conflict. Lock a shared parent row, keep a guarded counter, or use serializable isolation for every writer.
- Take locks in a consistent order, and don't make network calls while holding them. A lock with an expiry can lapse while its holder is still working, so the store must also reject writes from a stale holder.

Example in SQL, reserving a seat:

```sql
UPDATE seats SET reserved_by = :user_id
WHERE id = :seat_id AND reserved_by IS NULL;
-- 1 row updated: reserved. 0 rows: not available, so tell the user.
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "We check availability right before saving." | Two requests can both pass the check before either one saves. |
| "It's inside a transaction." | At common default isolation levels, two transactions can read the same value and both act on it. |
| "The odds of a collision are tiny." | Double clicks, retries and popular items make simultaneous requests routine. |

## Red Flags
- A read, a decision in application code, then an unconditional write.
- A conditional update whose affected row count is never checked.
- An in-memory lock or flag protecting state shared by several instances.
- A concurrency test that runs requests one after another, or that still passes with the protection removed.
