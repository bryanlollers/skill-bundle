---
name: spec-driven-development
description: "Drives implementation from a written, agreed specification that stays the source of truth as the code changes. Use when the user asks for SDD, spec-driven development, 'spec first', or contract-first work, when asked to implement from or update a spec, or when the project keeps maintained specs that its code must follow."
---

# Spec-Driven Development

## Goal
Build exactly what an agreed, written spec describes, and keep the spec and the code in step so that either one can be trusted.

## Why
Decisions made only in conversation or code are easy to lose and hard to review. A spec lets people correct the behavior while it is still cheap to change. Once the code drifts from it, the spec misleads everyone who relies on it.

## Spec Techniques

| Rule | What to do and why |
|---|---|
| Get agreement before writing code | Show the spec and its open questions to the user. Writing a spec and implementing it unseen skips the review it exists for. If the user has already approved it or told you to proceed, don't ask again. |
| Specify behavior that can be checked | Cover inputs, results, failures, limits and what is out of scope. Leave out internal design unless it is a real constraint. Replace words like "fast" with a number or an example. |
| Change the spec first | When behavior has to change, update the spec, get the change agreed, then update the code in the same piece of work. |
| Raise gaps and conflicts | If the spec is silent, contradicts itself, or disagrees with the request or the code, say so and ask which is right. Never settle it silently in code. |
| Trace each requirement both ways | Link every requirement to the code and a check that proves it, and every new behavior back to a requirement. This shows what is missing and what nobody asked for. |
| Use the project's own format and location | Look for existing specs before creating one, and update the one that covers the behavior. Two specs for one behavior will disagree. |

Match the size of the spec to the change. A small one may need only a few lines:

```markdown
### Password reset links
- R1: A link works once and expires 60 minutes after it is sent.
- R2: An expired or used link shows an error and offers a new link.
- Out of scope: reset by text message.
- Open: does requesting a new link cancel the old one?
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The spec doesn't say, so I'll do the sensible thing." | The next reader can't tell your guess from a decision. Raise it and record the answer. |
| "I'll update the spec once the code works." | It then records whatever was built, and usually doesn't get updated at all. |
| "The code is the real spec." | Code shows what happens, not whether it was intended. |

## Red Flags
- Code started while an open question could still change it.
- Behavior changed with no matching change to the spec.
- A requirement with no check, or new behavior that no requirement covers.
- A spec that lists classes and functions but not failures or limits.
