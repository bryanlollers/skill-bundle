---
name: documentation
description: "Writes clear READMEs, docstrings, and architecture docs that help readers use and maintain code. Use when docs are missing or out of date, or when the user asks for a README, docstrings, a guide, or an ADR."
---

# Documentation

## Goal
Give each audience (users, contributors, operators) the documentation it needs to get started and to make changes with confidence.

## Why
Undocumented code is costly to onboard onto and risky to change. Good docs cut repeated questions and keep knowledge from being lost when people move on.

## Documentation Techniques
- Write for a named reader: a new contributor, an API consumer or an operator. Each needs different docs, so don't mix them on one page.
- A README answers what this is, how to run it, how to test it and where to get help, with commands that work when pasted. Run each one, and tell the user which you couldn't run.
- Docstrings explain why and the contract (inputs, outputs, errors, side effects), not what the next line does.
- Record decisions that are costly to reverse in an ADR: context, decision, alternatives and consequences.
- Update docs in the same change as the code. Docs updated later aren't updated.

```markdown
# ADR 0007: Use PostgreSQL for order storage
Status: Accepted
Context: Orders need transactions across items and payments.
Decision: Store orders in PostgreSQL.
Alternatives: DynamoDB (no multi-item transactions without extra work).
Consequences: We run and back up a database cluster.
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The code is self-documenting." | Code shows what it does, not why, what it promises callers, or which options were rejected. |
| "I'll write the docs once it's stable." | It's never stable, and by then the reasons are forgotten. |

## Red Flags
- Setup steps in a README that fail when run on a clean machine.
- Comments that restate the code line by line.
- A behavior or config change with no matching doc change.
- A significant architecture choice with no recorded reason.
