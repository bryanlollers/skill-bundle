# Lifecycle Phases

What the six phases in this bundle mean, and why the skills are organized around them. For the skills in each phase and the authoring rules, see [`skill-anatomy.md`](skill-anatomy.md#lifecycle-phases). For worked examples, see [`skill-flow.md`](skill-flow.md).

## What they are

A phase is a stage that a software change passes through, from idea to running system. Each one answers a different question:

| Phase | Question it answers | It's finished when |
|---|---|---|
| Plan | What should we build, and in what pieces? | The work is clear enough to start and to check later |
| Design | What shape should the solution take? | The decisions that are costly to reverse are made |
| Build | How do we implement it well? | The change exists and handles real conditions, not only the happy path |
| Verify | Does it work, and how do we know? | There is evidence for each requirement, and known defects are dealt with |
| Ship | How does it reach users safely? | The change is delivered, documented and can be rolled back |
| Maintain | Is it still healthy, and what needs attention? | Never: what is learned here starts new work |

```
Plan → Design → Build → Verify → Ship → Maintain
  ↑                                        │
  └────────── new work and lessons ────────┘
```

Every skill belongs to one phase, the one where it is used most. The exception is `using-skills`, which sits outside the phases because it routes to all the others.

## Why the bundle is designed this way

- **Choosing gets easier.** An agent facing one long list has to compare every skill. Asking "what stage is this request at?" first narrows the list to a few.
- **Similar skills are easier to tell apart.** "Review this design" and "review this diff" share a word but sit in different phases, so they need different guidance.
- **Skipped work becomes visible.** Agents tend to jump straight to code. Walking through the phases prompts the questions "are the requirements clear?" and "how will we know it works?".
- **Expensive mistakes are caught early.** A wrong requirement or schema costs far less to fix before the code that depends on it exists.
- **Less is loaded at once.** An agent loads a few skills for the current phase instead of everything the whole task might need. The limit of three per phase keeps its context focused.
- **It isn't tied to a stack or an agent.** Every project plans, builds and ships in some form, whatever its language, framework or tools.
- **Gaps in the bundle are easier to spot.** Grouping by phase shows where coverage is thin when choosing which skills to add.

## Guides, not gates

The phases help an agent choose. They aren't a process to complete.

- **Skip what the request doesn't need.** A bug fix can start at Verify, and a Dockerfile tweak may need only Build.
- **Load a skill outside its phase when it fits.** `security-hardening` is a Build skill, but it can also help during a code review.
- **Go back when something changes.** If verification shows that a requirement was wrong, return to Plan.
- **Change the order when a skill calls for it.** Tests come before refactoring untested code, even though Verify is listed after Build.

Making the phases mandatory would add ceremony to small tasks and encourage agents to load skills they don't need.

## Alternatives and trade-offs

| Alternative | Drawback |
|---|---|
| One flat list | Works for a few skills, but gets harder to scan and compare as the bundle grows |
| By technology, such as frontend, backend and database | Skills like `debugging` and `code-review` apply to all of them, and it says nothing about what comes next |
| By role, such as developer, tester and operations | One agent often does all of these jobs in a single task |
| Several phases per skill | Matches real use more closely, but repeats skills in the index and makes it longer to read |

The cost of using one phase per skill is that some placements are judgment calls. `security-hardening` could sit in Design, Build or Verify. That is acceptable because the phase only organizes the index: a skill's description and cues decide when it loads.
