# Lifecycle Phases

What the seven phases in this bundle mean, and why the skills are organized around them. For the skills in each phase and the authoring rules, see [`skill-anatomy.md`](skill-anatomy.md#lifecycle-phases). For worked examples, see [`skill-flow.md`](skill-flow.md).

## What they are

A phase is a stage that a software change passes through, from idea to running system. Each one answers a different question:

| Phase | Question it answers | It's finished when |
|---|---|---|
| Define | Who has a problem, what outcome do they want, and how will we recognize success? | The outcome is clear enough to act on and to check later, or the user has the ideas they asked for |
| Plan | How do we divide the agreed work, and what must we understand first? | The work is in pieces that can each be delivered and checked, and the code it touches is understood |
| Design | What shape should the solution take? | The decisions that are costly to reverse are made |
| Build | How do we implement it well? | The change exists and handles real conditions, not only the happy path |
| Verify | Does it work, and how do we know? | There is evidence for each requirement, and known defects are dealt with |
| Ship | How does it reach users safely? | The change is delivered, documented and can be rolled back |
| Maintain | Is it still healthy, and what needs attention? | Never: what is learned here starts new work |

```
Define → Plan → Design → Build → Verify → Ship → Maintain
  ↑                                                 │
  └────────────── new work and lessons ─────────────┘
```

Every skill belongs to one phase, the one where it is used most. The exception is `using-skills`, which sits outside the phases because it helps an agent find all the others.

## Why the bundle is designed this way

- **The bundle is easier to browse.** Someone facing one long list has to compare every skill. Asking "what stage is this work at?" first narrows the list to a few. Agents don't need this step, because they choose by matching the request with each skill's `description`.
- **Similar skills are easier to tell apart.** "Review this design" and "review this diff" share a word but sit in different phases, so they need different guidance.
- **Skipped work becomes visible.** It's tempting to jump straight to code. Walking through the phases prompts the questions "are the requirements clear?" and "how will we know it works?".
- **Expensive mistakes are caught early.** A wrong requirement or schema costs far less to fix before the code that depends on it exists.
- **It isn't tied to a stack or an agent.** Every project plans, builds and ships in some form, whatever its language, framework or tools.
- **Gaps in the bundle are easier to spot.** Grouping by phase shows where coverage is thin when choosing which skills to add.

## Guides, not gates

The phases organize the skills. They aren't a process to complete, and they don't decide which skills load.

- **Skip what the request doesn't need.** A user asking for ideas can finish with ideas in Define. A precise change can start at Build, and a failure with an unknown cause can start at Verify.
- **Load a skill outside its phase when it fits.** `security-hardening` is a Build skill, but it can also help during a code review.
- **Go back when something changes.** Return to Define when feedback changes the desired outcome, such as a requirement that proves wrong. Return to Plan when only the division or order of the work changes.
- **Change the order when a skill calls for it.** Tests come before refactoring untested code, even though Verify is listed after Build.

Making the phases mandatory would add ceremony to small tasks and encourage agents to load skills they don't need.

## Alternatives and trade-offs

| Alternative | Drawback |
|---|---|
| One flat list | Works for a few skills, but gets harder to scan and compare as the bundle grows |
| By technology, such as frontend, backend and database | Skills like `debugging` and `code-review` apply to all of them, and it says nothing about what comes next |
| By role, such as developer, tester and operations | One agent often does all of these jobs in a single task |
| Several phases per skill | Matches real use more closely, but repeats skills in the tables and makes them longer to read |

The cost of using one phase per skill is that some placements are judgment calls. `security-hardening` could sit in Design, Build or Verify. That is acceptable because the phase only organizes the docs: a skill's `description` decides when it loads.
