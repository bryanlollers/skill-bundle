---
name: scope-definition
description: "Selects the smallest useful first release for an agreed goal, and records what is included, what is deferred and why. Use when choosing which capabilities belong in an MVP or first version, when a feature list is too large for the deadline or budget, or when the user asks 'what belongs in v1?', 'what can we cut?' or 'what can wait?'."
---

# Scope Definition

## Goal
Agree on the smallest release that lets someone reach a useful outcome from start to finish, with a clear list of what is included, what is deferred and why.

## Why
Releases grow because every feature sounds useful on its own. Without a shared outcome to test them against, the first version arrives late or contains parts that don't add up to anything usable.

## Scope Techniques
| Rule | What to do and why |
|---|---|
| Name the outcome first | State who can do what once the release is out, using what the user already said. If the goal is missing and would change the choice, ask for it and wait. If the user says to continue without answering, state your assumption and mark the scope as provisional. |
| Test each candidate against it | Include a capability only if the outcome fails without it. Consider a simpler version before including the full one. |
| Keep the release usable end to end | Check that a person can start, finish and get the benefit using only the included items. Add any missing step nobody listed, and say that you added it. |
| Keep necessary safeguards | Never defer the security, privacy, legal or data-loss protection that an included capability needs. If it costs too much, defer that capability too. |
| Explain each deferral | Give a reason, and what would bring the item back, such as evidence that people need it. Don't drop a requested item silently. |
| Recommend, then let the user decide | Commit to one recommended scope and name any close call. Treat it as agreed only after the user confirms. |
| Stop at the boundary | Leave out tickets, estimates and delivery order unless the user also asks for them. |

Example for a booking tool whose goal is "clients can book a lesson without calling":

```markdown
Outcome: A client books an open lesson time and knows it is confirmed.
Included: open times, booking a time, a confirmation message
Deferred: online payment (clients can pay in person for now),
          reviews (not needed to book, revisit if new clients ask for them)
```

## Red Flags
- An included list that leaves someone unable to finish the main activity.
- A requested capability that is neither included nor deferred.
- A deferral with no reason, or one that removes a safeguard an included feature needs.
- Tickets or estimates in the answer when the user only asked what to include.
