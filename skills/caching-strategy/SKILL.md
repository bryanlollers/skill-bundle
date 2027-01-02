---
name: caching-strategy
description: "Designs server-side and shared caches that never leak data between users and stay acceptably fresh. Use when deciding whether or how to cache responses, queries, or computed results, when cached data is stale or shown to the wrong user, when an expiring key overloads the database, or when the user asks 'should we cache this?', 'how long should we cache it?', or how to invalidate a cache."
---

# Caching Strategy

## Goal
Decide whether a cache is worth adding and, if so, define who may see each entry, how stale it may be, what invalidates it, and what happens when it misses or fails.

## Why
A cache is a second copy of the data that can be wrong. A key that leaves out the tenant shows one customer another's data, a missed invalidation shows old data as current, and a popular key expiring can take down the database it was protecting.

## Caching Techniques

| Rule | What to do and why |
|---|---|
| Read the code before advising | Find the code that builds the result and everything that writes its data. Name what differs by user or role, and each write path, in the answer. If the code isn't available, say so. |
| Confirm the cache is needed | Measure the cost and how often the same result is requested. Fix a missing index or repeated query first. |
| Put everything that changes the result in the key | Include tenant, user or permission scope, filters, locale and a format version. Take identity from the authenticated session, not from request input. |
| Check access before serving a hit | A cached entry must not outlive a revoked permission. |
| Keep private responses out of shared caches | Mark personalized HTTP responses `private` or `no-store`. Check what the CDN or proxy really uses as its key and which headers it ignores. |
| Agree on a staleness limit for each kind of data | State it as a time the user can accept or reject, such as "balances up to 30 seconds old". If nobody has given a limit, propose a specific one for this data with a reason, and mark it as unconfirmed. Don't leave it as "N minutes" or only ask. Read from the source for decisions about money, stock or access. |
| Invalidate on every write path | Include jobs, admin tools, imports and permission changes. Invalidate after the commit, or a reader can put the old value back. |
| Cache only complete, successful results | A stored error or partial result is served to everyone until it expires. |
| Always set an expiry | A slow reader can still store an old value after an invalidation. The expiry limits how long it lasts. Use versioned keys or conditional writes if that is too long. |
| Let one request refill a missing entry | Others wait briefly or get the stale value, if the staleness limit allows it. Give the refill lock a timeout, and vary expiry times so keys don't expire together. |
| Plan for the cache being down or empty | Use a short timeout and fall back to the source with limited concurrency. Confirm the source survives a cold start. |
| Limit size, and watch it | Set a memory limit and eviction policy. Track hit rate, evictions and source load. |
| Test what a cache gets wrong | Cover two users with different access, a read right after a write, and simultaneous misses on one key. |

Example key for an account dashboard:

```
dashboard:v3:tenant:{tenant_id}:user:{user_id}:range:{range}:locale:{locale}
```

Drop the user part only if everyone in the tenant sees exactly the same data.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The ID in the URL is enough for the key." | Two users can request the same URL and be allowed to see different things. |
| "A short TTL means we don't need invalidation." | Only if someone accepted that staleness. Users notice when their own change doesn't appear. |
| "If the cache is down, we just hit the database." | The database may have been unable to carry the full load for months. |

## Red Flags
- Caching advice that names no actual query, role difference or write path from the project.
- A key for private data with no tenant or user scope, or a shared cache storing personalized responses.
- A cache with no stated staleness limit, no expiry, or a write path that doesn't invalidate it.
- No test with two users, a read after a write, or simultaneous misses on one key.
