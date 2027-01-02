---
name: offline-support
description: "Builds apps that stay usable without a connection and sync people's work safely when it returns. Use when saving edits offline, when queued changes are lost after a restart or sent twice, when an offline edit conflicts with a newer one, when pending work meets an expired session or a different account, or when the user asks to 'make it work offline' or 'sync when back online'."
---

# Offline Support

## Goal
Let people keep working without a connection, show them what has and hasn't been saved to the server, and deliver every edit once without silently overwriting anyone's work.

## Why
An offline edit exists only on one device until it syncs. If it's dropped on a restart, sent under the wrong account or overwrites a newer change, the person has already been told it was saved and nobody else has a copy.

## Offline Support Patterns

| Rule | What to do and why |
|---|---|
| Define what works offline | List what can be read, created, edited and deleted. Disable the rest with a reason. Keep actions that need a live answer, such as payments or limited stock, online only. |
| Save the edit before confirming it | Write the change and its queue entry to durable storage in one transaction, then show it as pending. If the write fails, such as when storage is full, say so and keep the text on screen. |
| Make each queued edit complete | Store the fields in the example below. Queues outlive app updates, so keep code that can read older formats. |
| Show the real state | Mark each item pending, failed or synchronized, and never show 'saved' before the server accepts it. Give failed items a reason, and a way to retry, edit or copy the content. |
| Send without duplicates | Reuse the edit's ID on every attempt, and have the server save that ID with the change and return the first result for a repeat. Remove an entry only after the server confirms it. Send edits to one record in order, with one sender at a time across tabs or processes. |
| Detect conflicts on the server | Accept an edit only if the record still has the version it was based on. Otherwise keep both versions, and merge only where the rule is agreed, such as different fields. If not, let the person choose. Don't decide by device clock. |
| Treat deletions as edits | Queue them with a base version, and keep a marker on the server so another device's old copy can't bring the record back. Decide what happens when one person deletes what another edited, and don't discard the edit silently. |
| Keep the queue when the session expires | Pause, ask the person to sign in, and resume only if it's the same account. An authorization failure is not a reason to drop an edit. The server checks permission again when it arrives. |
| Separate accounts | Key local data, queues and caches by account. After a switch, hide the previous account's data and don't send its edits until that person signs in again, and never with the new account's credentials. |
| Warn before work can be lost | Before sign-out, clearing data or uninstalling where the app can detect it, say how many edits are pending and offer to sync or export them. On shared devices, decide how long private data stays and tell people. |
| Test the hard path | Edit offline, restart, switch accounts, change the record elsewhere, then reconnect. Also lose the server's reply after it has saved the edit. |

Check how the target platforms store data and run background work. Browsers can evict local data and may not sync in the background, so also sync when the app opens, ask for persistent storage where it's offered, and tell people about any limit that remains.

A queued edit:

```json
{
  "edit_id": "generated once, reused on every attempt",
  "account_id": "the author, not whoever is signed in at sync time",
  "record_id": "note-17",
  "base_version": 4,
  "change": { "title": "New title" },
  "format": 2,
  "state": "pending"
}
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The last write wins, which is fine." | The last to sync isn't the last to edit. A day-old offline change can erase newer work with no warning. |
| "We'll clear local data on sign-out." | That deletes the only copy of every pending edit. Warn first. |
| "If it fails, we retry." | If the reply was lost, a retry without the same ID creates a second record. |

## Red Flags
- A queue held only in memory, or an edit shown as saved before it's stored.
- A sync request that uses the current session without checking who wrote the edit.
- An update sent with no base version, or an entry removed before the server confirms it.
- An edit that the server rejects and the person never hears about.
