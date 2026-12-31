# Test Planning

For deciding what to test across a whole feature, or before replacing or rewriting something that already works.

## Choosing a test level

List what could go wrong, and rank it by how much harm it would do and how likely it is. Then pick the lowest level that can really show each failure.

| Risk | Lowest level that can catch it | Watch for |
|---|---|---|
| Wrong calculation, rule or edge case | Unit | Expected values copied from the code's own output instead of the requirement |
| Wrong query, constraint or transaction | Integration, with the same database engine as production | An in-memory substitute that behaves differently |
| Two services disagree on a message or response | Contract, checked on both sides | A mock that matches what the caller expects, not what the provider sends |
| Pages, sessions or redirects don't work together | End-to-end | Too many of these: they are slow and break easily, so keep them for the journeys that matter most |
| Too slow or fails under load | Load test | Small data sets and unrealistic traffic |

## Finding uncovered journeys

- List journeys from what users and other systems do: routes, scheduled jobs, webhooks, admin tools and support tasks. A list made from existing tests can't show what they miss.
- Follow each journey past the happy path: rejected input, a declined or slow dependency, a repeated request, a step abandoned halfway, and a user without permission.
- Match each journey to a test that checks its result. Code that merely runs during a test counts in a coverage report, but it isn't checked.
- Use past incidents, bug reports and production traffic, where available, to find paths nobody wrote down.

## Planning for a replacement

- Record what the old version does before changing it, including odd behavior that others may rely on. Ask which oddities are bugs, instead of silently keeping or fixing them.
- Write these tests against an interface both versions share, so the same tests run on the old and the new one.
- Where real inputs are available and allowed, run them through both versions and compare the results. Remove personal data first, and make sure the comparison can't charge, email or save twice.
- Cover the switch itself: work in progress when it happens, data written by one version and read by the other, and going back.

## Reporting the plan

Order the rows by risk, and include what won't be tested:

| Risk | Journey | Level | Status |
|---|---|---|---|
| Customer charged twice | Payment retried after a timeout | Integration | Missing, write first |
| Wrong total with a discount | Checkout with a coupon | Unit | Covered by `test_coupon_total` |
| Old browser can't pay | Checkout on an unsupported browser | None | Not covered: under 1% of orders, accepted by the product owner |

Mark a row as covered only after reading the test. Say which risks are assumptions, and who should accept the ones left uncovered.
