---
name: data-privacy
description: "Handles personal data so it is collected only when needed, protected, kept no longer than necessary, and deletable on request. Use when collecting, storing, logging, or sharing personal information such as names, emails, addresses, health, or payment data, when adding analytics that may capture it, when handling consent, retention, export, or deletion, or when the user asks about meeting GDPR, CCPA, or HIPAA."
---

# Data Privacy

## Goal
Collect and keep only the personal data the product needs, protect it wherever it flows, and be able to export or delete it on request.

## Why
Personal data that's over-collected, logged or kept forever turns every breach into a serious one and can break privacy laws with heavy fines. Retrofitting deletion and consent across many systems is far harder than designing for it.

## Privacy Techniques
| Rule | What to do and why |
|---|---|
| Collect only what a feature needs | Record why each field is collected. Don't reuse it for another purpose without checking that the purpose allows it. |
| Keep it out of logs, analytics, error reports and URLs | Mask or tokenize it at the point of capture. |
| Get consent before it's needed | Where processing relies on consent, don't load trackers or send data until it's given. Record what was agreed to, which wording and when. Make withdrawing as easy as agreeing, and have it stop the processing everywhere. |
| Set a retention period for each kind | Delete or anonymize automatically when it ends. Data that can still be linked back to a person, such as a hashed email, isn't anonymous. |
| Know every place it lives | Include search indexes, caches, exports, files, logs, backups and third parties. A request can't be met for a copy nobody listed. |
| Verify who is asking | Confirm identity before exporting or deleting, in proportion to the harm. Otherwise the export itself is the breach. Leave other people's data out of it. |
| Prove a deletion worked | Track each store and third party until it confirms, retry failures, then search for the person again. Never report it as done while a store is pending, and treat a listed store that is missing or unreadable as a failure, not as clean. Any backup or export made during the deletion is a new copy, so include it in that search, give it an expiry date and delete it too. Reapply deletions after restoring a backup. |
| Check what must be kept | Legal holds and tax or payment records can override deletion. Keep only what's required, and restrict access to it. |
| Protect it | Encrypt sensitive fields at rest, and limit and log who can read them. Don't copy production data into test environments unmasked. |
| Flag legal questions | Which law applies, its deadlines and the lawful basis are for the privacy owner or counsel to decide. List them as open questions, and never claim the result is compliant. |

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Let's store it, it might be useful later." | Data you don't have can't leak, and keeping data without a purpose can itself break privacy laws. |
| "It's only in the debug logs." | Logs are copied to many systems, kept for a long time, and read by many people. |
| "We'll handle deletion requests manually." | Manual deletion misses copies, and it doesn't scale once requests arrive regularly. |

## Red Flags
- New personal-data fields with no stated purpose or retention period.
- Personal data in log lines or analytics events, or sent to a third party with no record of it.
- No way to find and delete all data for a given user, or a deletion reported as done with no check of each store.
- An export sent without verifying the requester, or tracking that starts before consent.
