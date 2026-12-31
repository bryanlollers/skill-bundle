---
name: domain-driven-design
description: "Shapes code around a model of the business domain, its language, and its rules. Use when the user asks for DDD, domain-driven design, 'domain-driven development', or domain modeling, when they mention bounded contexts, aggregates, ubiquitous language, value objects, or context maps, or when changing a project already organized around them."
---

# Domain-Driven Design

## Goal
Produce a model whose names, boundaries and rules match how the business works, with each rule enforced in one clear place.

## Why
When code uses different words and boundaries from the business, every change needs translating and rules get scattered or contradicted. Modeling also has a cost, so it pays off where the rules are complex, not in every part of a system.

## Domain Modeling Patterns

| Rule | What to do and why |
|---|---|
| Use the business's words | Take names from domain experts, project docs and existing code, and use the same ones in code and conversation. Ask when a term or rule is unclear. Don't invent either. |
| Split where a word changes meaning | An "order" in sales and in shipping can have different data and rules. Give each its own model in its own bounded context instead of one shared class. A context can be a module, and doesn't have to be a separate service. |
| Draw aggregates around rules | Group only the data that must be correct together at every commit, and change it through one root. Large aggregates cause contention, while rules split across several can be broken. |
| Refer to other aggregates by ID | Normally change one aggregate per transaction, and update others afterwards, such as through a domain event. If the business can't accept the delay, reconsider the boundary. |
| Put rules in the model | Prefer `order.cancel()`, which refuses a shipped order, to a status setter that relies on every caller to check. Use value objects for concepts such as money, so invalid values can't be created. |
| Translate at the edges | Convert external and other contexts' data into your own terms where it enters, so their changes don't spread through the model. |
| Model only where the rules are complex | Use plain create, read, update and delete code elsewhere, and say which parts you left simple and why. |

Follow the project's existing layers and base classes. Check how its persistence library loads and saves an aggregate, and whether concurrent changes are detected, because a rule checked in memory can still be broken by two requests at once.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "One shared `Customer` class avoids duplication." | It collects every team's fields and rules, and any change can break the others. The same word doesn't mean the same concept. |
| "DDD needs repositories, factories and events everywhere." | Those are optional tools. Without a shared language and sound boundaries, they are only extra layers. |
| "Each bounded context should be a microservice." | A context is a boundary of meaning. Deploying it separately is another decision, with its own costs. |

## Red Flags
- Entities with only getters and setters, while the rules sit in services or controllers.
- One transaction that changes several aggregates with no stated reason.
- Names such as `Manager` or `Data` where the business has its own word.
- Another system's field names or status codes used inside the model.
