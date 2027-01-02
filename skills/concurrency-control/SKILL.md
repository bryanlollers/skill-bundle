---
name: concurrency-control
description: "Protects data and business rules when several requests, processes, or threads act on the same state at once. Use when users compete for limited stock, seats, or balances, when code reads a value and then writes based on it, when updates are lost or deadlock, when choosing locks or isolation levels, or when the user asks to 'fix this race condition', 'stop double booking', or prevent overselling."
---

# Concurrency Control

## Goal
Keep each business rule true however operations overlap, enforce it where all writers must pass, and prove it with a test that makes them overlap.

## Why
Code that checks and then writes works in every single-user test and fails under real traffic. The result is oversold stock, lost edits or double spending, which is hard to reproduce and expensive to put right.

## Concurrency Techniques
Pick the protection that matches the rule:

| Scenario | Recommended action |
|---|---|
| A change depends on one row's current value | Use a conditional update that repeats the check in its `WHERE` clause, or lock the row before reading it. Check the affected row count, and treat 0 as a refusal. |
| Only one record may exist | Add a unique constraint and handle the violation. |
| The rule spans rows, such as a total or a limit | Lock a shared parent row, keep a guarded counter, or use serializable isolation for every writer. Updating separate rows doesn't conflict. |
| A lock can expire while its holder is still working | Have the store reject writes from a stale holder, for example by checking a version that rises with each lock. |

These apply in every case:

- State the rule that must hold, then find every path that writes to that state, including jobs and admin tools. One unprotected writer breaks it.
- Make the check and the write one atomic step in the shared store. An in-process lock doesn't cover other instances.
- A transaction alone doesn't prevent races. Check what the isolation level in use guarantees in the deployed database. Where it can abort a conflicting transaction, retry all of it, including its reads, with a limit.
- Take locks in a consistent order, and don't make network calls while holding them.
- Test with operations that really overlap, and confirm the test fails with the protection removed. If you can't run one against the real database engine, say the protection is unproven.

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
