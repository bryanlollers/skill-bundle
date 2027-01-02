---
name: legacy-modernization
description: "Plans the staged replacement of a working system, framework, or platform, with a way back at each stage. Use when rewriting, replacing, or retiring an existing system, when splitting a monolith, when moving to a new language, framework, or platform, when planning a cutover or parallel run, or when the user asks 'should we rewrite this?' or 'how do we get off the old system?'."
---

# Legacy Modernization

## Goal
Move users and data off the old system in stages that each deliver value and can be undone, until the old system is switched off.

## Why
A system that has run for years holds rules nobody wrote down. A big-bang rewrite discovers them all on launch day, and a migration that stalls halfway leaves two systems to run instead of one.

## Modernization Patterns

| Rule | What to do and why |
|---|---|
| Question the rewrite | Name the problem being solved, then compare replacement with refactoring, upgrading in place, buying, and leaving it alone. Old isn't a problem by itself. |
| Inventory real use | Look beyond the code: traffic, scheduled jobs, reports, exports, and anything that reads the database directly. Include rare work such as year-end. Ask before dropping what looks unused. |
| Slice by records, not by action | Move every action that writes the same record in one cutover: create, change and cancel together. Switching them one at a time gives that record two write owners. To make a slice smaller, move fewer records, such as one region or those created after a date. Start small, with real users, behind a routing point that can send each record to either system. |
| Give each piece of data one write owner | At every stage, one system accepts writes and the other gets a copy. Don't have the application write to both independently: one write can fail and leave them disagreeing. |
| Move readers in time | List each report, script and job that reads the old data. Until it has moved, keep copying changes to where it reads, or it goes stale without an error. |
| Translate at the border | Convert between the old and new models in one place, so the new system doesn't inherit the old one's shape. |
| Prove parity | Run real inputs through both where allowed, without charging, emailing or saving twice. Have a business owner mark each difference as a bug, an intended change, or a rule to keep. |
| Define the cutover and the way back | Set measurable conditions for going ahead and for stopping. Cover work in progress, and how data written since the switch gets back to the old system. Name the point after which going back is no longer possible. |
| Finish each slice | Give the old version a retirement owner and date. Check for remaining callers and records that must be kept, then remove its code, jobs, access and data. |

Record each slice:

```
Slice:       invoices created from 1 March: create, pay and refund together
Write owner: new system for these, old for earlier ones; changes copied to the other
Readers:     tax report reads the old copy; moves before copying stops
Parity:      30 days of invoices compared; 4 differences, all classified
Go / stop:   no unexplained differences / error rate above 1% for 10 min
Way back:    route to old, after copied invoices are reconciled
No return:   when copying back to the old system stops
Retire old:  owner and date
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "A clean rewrite is faster." | It delivers nothing until it matches years of behavior, while the old system keeps changing. |
| "The code shows everything it does." | It doesn't show who depends on the output, or which oddities they rely on. |
| "We can always switch back." | Only if the old system has the data written since the switch. Rehearse it. |

## Red Flags
- A plan where nothing reaches real users until the end.
- Two systems accepting writes for the same record, including a plan that switches its create, change and cancel actions at different times.
- A way back that doesn't mention data written after the cutover, or a reader of the old data with no step that moves it before copying stops.
- A migrated slice whose old version has no retirement owner or date.
