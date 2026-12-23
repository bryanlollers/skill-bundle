# Skill Anatomy

The conventions for writing a skill in this bundle. Every skill in [`skills/`](../skills/) follows them.

## Layout

Each skill is its own folder under `skills/`, with a single `SKILL.md` inside:

```
skills/
  <skill-name>/
    SKILL.md
```

- Folder names are lowercase kebab-case, such as `code-review` or `database-schema-design`.
- The folder name must match the `name` field in the frontmatter.

## Template

```markdown
---
name: <skill-name>
description: "<Verb>s <what the skill provides, in third person>. Use when <trigger 1>, when <trigger 2>, or when the user asks for/mentions <phrases>."
---

# <Skill Title>

## Goal
<The outcome the skill produces, in one or two sentences.>

## Why
<Why that outcome matters and what goes wrong without it, in two or three sentences.>

## <Topic> Techniques            <!-- optional, e.g. "Safe Migration Patterns" -->
- <Rule, "never", or known trap, with a short reason>
<Code example, template, or config, if it prevents mistakes>

## Common Rationalizations       <!-- optional -->
| Rationalization | Reality |
|---|---|
| "<Excuse an agent uses to skip the right approach>" | <Why the excuse is wrong> |

## Red Flags                     <!-- optional -->
- <Observable sign that the skill is being ignored, also a review checklist item>
```

## Frontmatter

Two fields are required: `name` and `description`.

### Description rules

1. **What first, in the third person.** Start with what the skill does: "Reviews a diff…", "Designs relational schemas…". Don't write "Review…", "I review…" or "You can…".
2. **Then when.** Follow with one or more clear "Use when…" trigger conditions. Every description has both parts.
3. **Don't summarize the workflow.** Say what the skill provides, not how it does it. Write "Finds the root cause of bugs", not "by reproducing it, forming hypotheses, and verifying the fix". The method belongs to the body, or to the agent.
4. **At most 1024 characters.**

**Why this matters:** agents find skills by reading descriptions. The description is put into the agent's system prompt, so it has to say both what the skill provides and when to use it. A workflow summary takes up that space without helping the agent choose. It can also lead the agent to follow the summary instead of loading the skill.

### Trigger guidance

- **Triggers:** cover all three of these:
  - situations, such as "when a test fails for no obvious reason"
  - tasks, such as "before merging changes to critical paths"
  - words a user is likely to say, such as 'make it faster', OWASP or GitHub Actions
- **Quoting:**
  - Put the whole value in double quotes so colons and other punctuation can't break the YAML.
  - Use single quotes inside the value, such as `'review'`. Never use double quotes inside.
- **Avoid broad triggers** that match most tasks, such as "building a feature" or "committing code".
- **Length:** ours run about 250–400 characters, well under the limit.

## Body

Under the H1 title, the body has two required sections, then up to three optional ones, in this order.

| Section | Contains | Length |
|---|---|---|
| `## Goal` | What a successful result looks like | 1–2 sentences |
| `## Why` | Why that result matters, and the cost of skipping it | 2–3 sentences |
| `## <Topic> Techniques` / `Patterns` *(optional)* | Rules and traps for specific scenarios, plus code examples, templates or config | 3–5 bullets, plus at most one short example |
| `## Common Rationalizations` *(optional)* | A table of excuses agents use to skip the right approach, each with why it's wrong | 2–4 rows |
| `## Red Flags` *(optional)* | Observable signs that the skill is being violated; doubles as a review checklist | 3–4 bullets |

### When to add the optional sections

Add each one only when it adds something the Goal and Why don't. Leave it out rather than fill it with generic advice. A skill can have any combination of the three.

- **Techniques / Patterns:** name the heading after the topic, such as "Safe Migration Patterns" or "Debugging Techniques". It must end in "Techniques" or "Patterns". Add it when a skill has rules that are non-obvious or costly to miss, or when a concrete example prevents a common mistake. Keep it to rules and examples, never an ordered step-by-step workflow.
- **Common Rationalizations:** add it when agents are likely to talk themselves out of the right approach, such as skipping a reproduction, a test or a rollback. Quote the excuse the way an agent would phrase it.
- **Red Flags:** add it when violations can be seen in a diff, log or behavior. Each bullet should be something a reviewer can check.

Leave these out of the body:

- **No `## Use when` section.** Triggers go in the `description` only. A copy in the body is read only after the skill has already loaded, so it does nothing.
- **No `## Steps` section.** A skill states the outcome and the reason for it, and the agent works out the method itself. Rules that must not be missed go in the Techniques section.

### Exception: `using-skills`

[`skills/using-skills/SKILL.md`](../skills/using-skills/SKILL.md) is the meta skill that sends agents to the other skills. It is the only skill that uses two different sections after Goal and Why, instead of the optional ones:

- `## How to route`: the rules for picking and loading a skill
- `## Skill index`: one row for every other skill, with short cues for when to pick it

No other skill may add sections beyond those listed in the body table.

## Lifecycle phases

Every skill belongs to exactly one phase: the one where it is used most. The phase is recorded in the `using-skills` **Skill index** and the README, not in frontmatter.

| Phase | Covers | Skills |
|---|---|---|
| Plan | Deciding what to build and splitting it into work items | requirements-clarification, task-breakdown, codebase-onboarding |
| Design | Shaping the solution before code: architecture, interfaces, data, visuals | system-design, api-design, database-schema-design, ui-design |
| Build | Implementing the change | component-design, frontend-state-management, refactoring, containerization, security-hardening, accessibility, error-handling, configuration-management, internationalization, data-privacy, infrastructure-as-code |
| Verify | Showing the change works and finding defects | writing-tests, code-review, ai-code-cleanup, debugging, mistake-prevention |
| Ship | Delivering the change to users | git-workflow, ci-cd-pipeline, release-management, documentation |
| Maintain | Keeping the system healthy after release: monitoring, incidents, upkeep | observability, incident-response, dependency-management, performance-optimization |

Phases are a guide, not gates. Agents go through them in order and skip any phase a request doesn't need. A bug fix can start at Verify.

To place a new skill, ask in which phase it is used most. A skill can still load in other phases when its cues match.

## Writing style

- Write in plain, direct language. Descriptions use the third person ("Designs…", "Writes…").
- Keep each skill to one topic. If you need "and" to describe it, split it into two skills.
- Before adding a skill, check that no existing skill already covers its triggers.

## Checklist

- [ ] The folder is `skills/<kebab-name>/SKILL.md`, and `name` matches the folder name.
- [ ] The `description` is quoted, has no double quotes inside, starts with what the skill does in the third person, includes a "Use when…" clause, doesn't summarize the workflow, and is at most 1024 characters.
- [ ] The body has `## Goal` and `## Why`. Any optional sections (`## <Topic> Techniques`/`Patterns`, `## Common Rationalizations`, `## Red Flags`) come in that order and only where they add real value.
- [ ] Running `grep -c "^## " skills/<name>/SKILL.md` prints a number from `2` to `5`.
- [ ] The skill belongs to exactly one phase, and has a row in the `using-skills` **Skill index** and in the README table for that phase.
- [ ] Running `scripts/check-skill-index.sh` prints `OK`.

## Example

See [`skills/debugging/SKILL.md`](../skills/debugging/SKILL.md).
