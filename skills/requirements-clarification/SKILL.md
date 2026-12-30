---
name: requirements-clarification
description: "Turns vague requests and ideas in everyday language into clear, testable requirements and the engineering terms they map to. Use when a request is ambiguous or underspecified, when the user describes an idea without technical vocabulary or says 'I have an idea for an app' or 'I'm not technical', when starting a feature with no spec, when stakeholders disagree on scope, or when the user asks for user stories, acceptance criteria, or a PRD."
---

# Requirements Clarification

## Goal
Make sure everyone agrees on what is being built, for whom, and how "done" will be checked, captured as concise user stories with testable acceptance criteria and explicit non-goals.

## Why
Most rework comes from building the wrong thing, not from building it badly. A few clarifying questions up front are far cheaper than discovering a misunderstanding after the code is written and reviewed.

## Clarification Techniques
- Restate the idea in the user's own words first, then add the engineering term with a short plain explanation. Use the term in the spec and the plain words with the user.
- When a phrase could mean several things, ask about what the user would see or do, not about technology. Ask only the questions whose answers change what gets built, and settle what the user wants before asking how it should work. Hold any question that depends on an earlier answer.
- Don't let a translation add scope. Include only what the idea needs, and offer anything extra as a separate choice.
- Make the technical choices the user can't judge, and say what you chose. Explain in plain words any that affect cost, privacy, lost data or what people will see, and let the user decide those.

Example translations:

| The user says | It could mean | Ask |
|---|---|---|
| "It should remember me" | Persistent sign-in, or saved preferences | "Should it keep you signed in, or only remember your settings?" |
| "Make it work with bad internet" | Offline support, or retries and timeouts | "Should people be able to keep working with no connection at all?" |
| "Send it later" | A scheduled send, or a background job | "Should it go out at a time you pick, or right away without making people wait?" |

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The request is clear enough, I'll just start." | Ambiguities found after coding cost a rewrite. A two-minute question costs two minutes. |
| "I'll make a reasonable assumption." | Unstated assumptions become hidden requirements. State each assumption and get it confirmed. |

## Red Flags
- A question the user can't answer without technical knowledge, such as "SQL or NoSQL?", or about a feature the user hasn't confirmed, such as how to sign in before they've said they want accounts.
- Work starts with no acceptance criteria.
- No non-goals are stated, so scope keeps growing.
- Requirements say how to build it instead of what the user needs.
