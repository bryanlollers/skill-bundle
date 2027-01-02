---
name: requirements-clarification
description: "Settles what a proposed feature should do and how to check it, when its behavior is missing, ambiguous or disputed. Use when a requested capability could reasonably mean different things, when stakeholders disagree about expected behavior, or when the user asks to 'help me define this feature', write user stories, or establish acceptance criteria."
---

# Requirements Clarification

## Goal
Confirm what a proposed capability should do and how to check that it does. Match the detail to the gap: one sentence for a small ambiguity, and user stories, acceptance criteria and exclusions for a whole feature.

## Why
Most rework comes from building the wrong thing, not from building it badly. A few clarifying questions up front are far cheaper than discovering a misunderstanding after the code is written and reviewed.

## Clarification Techniques
| Rule | What to do and why |
|---|---|
| Look before asking | Settle factual questions from the conversation and the relevant code or docs. Ask the user only about choices those can't settle. |
| Restate the idea | Use the user's own words first, then add the engineering term with a short plain explanation. Use the term in any written requirements and the plain words with the user. |
| Settle the meaning before the details | If a key phrase has two or more credible meanings that would lead to different products, ask which one is meant, as in the examples below. Do this even if one seems obvious, because a question about details, such as which fields to store, hides the choice you already made. If you have no credible alternatives to offer, ask an open question instead of inventing some. |
| Ask only what changes the result | Settle what the user wants before asking how it should work, and leave out any question that only matters under one possible meaning. Ask about what the user would see or do, not about technology. |
| Wait for the answers | While an open question would change what gets built, end with the questions. Don't draft requirements that depend on the answer, and don't build a first version. Having nobody available to answer isn't permission to go ahead. |
| Go ahead only when told to | If the user says to start without answering, list your assumptions and build only what is easy to undo. |
| Don't add scope | Include only what the idea needs, and offer anything extra as a separate choice. |
| Make the technical choices the user can't judge | Say what you chose. Explain in plain words any that affect cost, privacy, lost data or what people will see, and let the user decide those. |
| Keep a small answer small | When one answer settles a small ambiguity, confirm the behavior and the expected result in one sentence, such as "You'll stay signed in on this device until you sign out." Don't add stories or a list of exclusions. |
| Write testable requirements for a feature | When defining a whole feature, or when the user asks for them, write user stories once the questions are settled. Give each one acceptance criteria that can pass or fail, and list what is out of scope. Describe what the user needs, not how to build it. |
| Bring disagreements into the open | Where stakeholders disagree, record each position and ask who decides. |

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
| "I'll make a reasonable assumption." | Unstated assumptions become hidden requirements. State each assumption, and get it confirmed or mark it as unconfirmed. |
| "Nobody can answer, so I'll build something easy to undo." | The user still has to review and discard the wrong product. The questions are the useful result. |

## Red Flags
- A question the user can't answer without technical knowledge, such as "SQL or NoSQL?", or about a feature the user hasn't confirmed, such as how to sign in before they've said they want accounts.
- Work starts on an ambiguous request with no confirmed behavior, or no way to check it.
- A feature definition with no exclusions, or one that says how to build it instead of what the user needs.
- Stories and criteria nobody asked for, written to settle a one-sentence ambiguity.
