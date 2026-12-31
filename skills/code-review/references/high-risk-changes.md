# High-Risk Changes

Extra checks and example findings for changes to payments, permissions, stored data, jobs, webhooks, caching or shared interfaces. The list isn't complete. Each question is a place to look, not a finding.

## Checks that are easy to miss

- Is a job queued, or a message sent, before the transaction it depends on commits?
- Does an outside call run inside a transaction or lock, or succeed when the local write then fails?
- Is an incoming webhook's signature verified on the raw body before the event is trusted?
- Does a cache key include everything the result depends on, such as the tenant, user or role?
- Can a caller set fields they shouldn't, such as owner, role, price or status?
- Can a negative, zero or oversized amount pass a limit check?
- Can existing rows violate a new constraint, type or default?
- During a deploy, can an old worker receive a job or message it doesn't know?
- Do defaults, ordering, null handling or error codes change for existing callers?
- Does a function hide a side effect, such as a `get` that also writes?

## Example findings

A race, with no prefix because it is a required change:

**Coupon can be used more often than its limit** — `coupons.py:31`
Failure: with one use left, two simultaneous checkouts both read the old count and both pass.
Fix: update in one statement with `WHERE uses < max_uses`, and reject when no row changed.

A missing access check:

**Critical: Any signed-in user can read any invoice** — `routes/invoices.js:12`
Failure: a user changes the ID in the URL and gets another customer's invoice.
Fix: look it up by both ID and the signed-in user's account, and return 404 when nothing matches.

A maintainability problem, with a cost instead of a failure:

**Consider: Refund limit is now defined in three places** — `refunds/admin.py:22`
Cost: the next change to the limit must be made in all three, and missing one lets refunds through.
Fix: call the existing `refund_limit()` helper.

Not worth reporting: "Rename `res` to `response`." The meaning is clear, and nothing would go wrong.

## Stack-specific considerations

If a finding depends on isolation levels, migration locks, default timeouts or a framework's built-in protection, check it for the version in use, or say in the finding what is unverified.
