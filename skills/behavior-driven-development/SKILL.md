---
name: behavior-driven-development
description: "Drives development from concrete examples of behavior, written in business language and agreed with stakeholders. Use when the user asks for BDD, behavior-driven development, example mapping, Gherkin, or 'Given/When/Then' scenarios, when writing or changing feature files, or when the project already uses executable scenarios."
---

# Behavior-Driven Development

## Goal
Agree on concrete examples of what the system should do, in words the business uses, and let those examples decide what gets built and how it is checked.

## Why
People can agree on a general rule and still expect different results from it. Working through examples exposes those differences before any code exists. Scenarios that only describe screens and clicks lose that benefit and break whenever the interface changes.

## Scenario Techniques
- Agree on the examples before automating or building them. If nobody can confirm one now, mark it as an assumption and ask about the results that change what gets built.
- For each rule, give an example that meets it, one that doesn't, and one exactly at the limit. If the rule doesn't settle a case, ask. Never invent the policy.
- Describe one behavior per scenario, with a single action under When and a result the user or business can observe under Then. Leave out clicks, selectors, endpoints and table names.
- Run scenarios against the real behavior, below the user interface where that is enough. A step that stubs out the rule it checks proves nothing. See each new scenario fail before building the behavior.
- Use the project's existing scenario tool, step definitions and wording. Without one, ordinary tests with Given/When/Then names work, so don't add a tool unless the user wants it.

```gherkin
Rule: Unused items can be returned within 30 days of delivery

  Scenario: Return requested on the last allowed day
    Given an unused lamp delivered 30 days ago
    When the customer requests a return
    Then the return is accepted
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll write the scenarios after the code, as documentation." | They then describe what was built, not what was agreed, and the misunderstandings stay hidden. |
| "The limit is obvious, I'll pick one." | Whether day 30 counts is a business decision. A guess written as a scenario looks like agreed policy. |
| "It uses Given/When/Then, so it's BDD." | The format is optional. Agreeing on the examples is the point. |

## Red Flags
- Scenarios that mention buttons, selectors, status codes or database rows when the behavior isn't about them.
- Several When steps in one scenario, or a Then that nobody outside the code could observe.
- Rules with only a successful example.
- Scenarios presented as agreed when no stakeholder has seen them.
