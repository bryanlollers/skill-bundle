---
name: data-privacy
description: "Handles personal data so it is collected only when needed, protected, kept no longer than necessary, and deletable on request. Use when storing or processing personal information such as names, emails, addresses, health, or payment data, when adding analytics or logging that may capture it, or when the user mentions PII, GDPR, CCPA, HIPAA, consent, data retention, or deletion requests."
---

# Data Privacy

## Goal
Collect and keep only the personal data the product needs, protect it wherever it flows, and be able to export or delete it on request.

## Why
Personal data that's over-collected, logged or kept forever turns every breach into a serious one and can break privacy laws with heavy fines. Retrofitting deletion and consent across many systems is far harder than designing for it.

## Privacy Techniques
- Collect only the fields a feature needs, and record why each one is collected.
- Keep personal data out of logs, analytics, error reports and URLs. Mask or tokenize it at the point of capture.
- Set a retention period for each kind of personal data, and delete or anonymize it automatically when it ends.
- Know every place a user's data lives, including backups, caches and third parties, so export and deletion requests can be met.
- Encrypt sensitive fields at rest and limit who and what can read them.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Let's store it, it might be useful later." | Data you don't have can't leak, and keeping data without a purpose can itself break privacy laws. |
| "It's only in the debug logs." | Logs are copied to many systems, kept for a long time, and read by many people. |
| "We'll handle deletion requests manually." | Manual deletion misses copies, and it doesn't scale once requests arrive regularly. |

## Red Flags
- Emails, names, tokens or other personal data in log lines or analytics events.
- New personal-data fields with no stated purpose or retention period.
- Personal data sent to a third-party service with no record of it.
- No way to find and delete all data for a given user.
