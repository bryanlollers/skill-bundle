# Skill Anatomy

The conventions for writing a skill in this bundle. Every skill in [`skills/`](../skills/) follows them.

## Layout

Each skill is its own folder under `skills/`, with a `SKILL.md` inside and, only where it helps, a few reference files:

```
skills/
  <skill-name>/
    SKILL.md
    references/        # optional
      <topic>.md
```

- Folder names are lowercase kebab-case, such as `code-review` or `database-schema-design`. Reference file names are too, and they name a technical topic, such as `safe-migrations.md`.
- The folder name must match the `name` field in the frontmatter.

## Template

```markdown
---
name: <skill-name>
description: "<Verb>s <engineering outcome, in third person>. Use when <specific task>, when <observable situation or symptom>, or when the user asks for <natural-language phrases>."
---

# <Skill Title>

## Goal
<The outcome the skill produces, in one or two sentences.>

## Why
<Why that outcome matters and what goes wrong without it, in two or three sentences.>

## <Topic> Techniques            <!-- optional, e.g. "Safe Migration Patterns" -->
- <Rule, "never", or known trap, with a short reason>
<Code example, template, or config, if it prevents mistakes>
- For <specific scenario>, see [<Topic>](references/<topic>.md).   <!-- optional -->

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
4. **At most 1024 characters.** Aim for 250–400.

Every description must also meet these criteria:

| Criterion | Requirement |
|---|---|
| Outcome | The first sentence states the specific engineering capability. |
| Task triggers | Names concrete actions the skill supports. |
| Situation triggers | Includes problems, symptoms or decisions the user would recognize. |
| Natural language | Includes phrases a user would realistically say. |
| Specificity | Can be told apart from the closest alternatives. Compare them side by side. |
| Intent | Ties every topic word to the work being requested. |
| Independence | Makes sense without `using-skills` or any other skill, and names neither. |
| Accuracy | Promises only what the body covers. |
| Portability | Uses agent-agnostic language and general engineering terms. |

Leave out implementation steps, rules about which skill wins, and when to open a reference.

**Why this matters:** agents find skills by reading descriptions. The description is put into the agent's system prompt, so it has to say both what the skill provides and when to use it. A workflow summary takes up that space without helping the agent choose. It can also lead the agent to follow the summary instead of loading the skill.

### Trigger guidance

- **Triggers:** cover all three of these:
  - situations, such as "when a test fails for no obvious reason"
  - tasks, such as "before merging changes to critical paths"
  - words a user is likely to say, such as 'make it faster' or 'add retries'
- **Quoting:**
  - Put the whole value on one line, in double quotes, so colons and other punctuation can't break the YAML.
  - Use single quotes inside the value, such as `'review'`. Never use double quotes inside.
- **Avoid broad triggers** that match most tasks, such as "building a feature" or "committing code".
- **Name the work, not only the topic.** "When handling file uploads" also matches someone asking how uploads work. Write "when building or changing file uploads".
- **Never trigger on a technology or topic name alone.** "When the user mentions Terraform" also matches a question about it. Write "when writing or reviewing Terraform or similar definitions". A methodology is the exception, because naming it is how a user asks for it.
- **Don't treat everyday wording as unclear.** It should help identify the work, not select `requirements-clarification` by itself.
- **Keep boundaries in the descriptions.** An agent that discovers skills natively may see only the description when it chooses. When two skills get confused, sharpen both descriptions by naming the work each one is for, without naming the other skill.

## Body

Under the H1 title, the body has two required sections, then up to three optional ones, in this order.

| Section | Contains | Length |
|---|---|---|
| `## Goal` | What a successful result looks like | 1–2 sentences |
| `## Why` | Why that result matters, and the cost of skipping it | 2–3 sentences |
| `## <Topic> Techniques` / `Patterns` *(optional)* | Rules and traps for specific scenarios, plus code examples, templates or config | 3–5 bullets, not counting a link to a reference, or a table of rules or scenarios, plus at most one short example. As a last resort, 3–5 `###` subsections with at most one short example each |
| `## Common Rationalizations` *(optional)* | A table of excuses agents use to skip the right approach, each with why it's wrong | 2–4 rows |
| `## Red Flags` *(optional)* | Observable signs that the skill is being violated; doubles as a review checklist | 3–4 bullets |

### When to add the optional sections

Add each one only when it adds something the Goal and Why don't. Leave it out rather than fill it with generic advice. A skill can have any combination of the three.

- **Techniques / Patterns:** name the heading after the topic, such as "Safe Migration Patterns" or "Debugging Techniques". It must end in "Techniques" or "Patterns". Add it when a skill has rules that are non-obvious or costly to miss, or when a concrete example prevents a common mistake. Keep it to rules and examples, never an ordered step-by-step workflow. When the rules don't fit in five short bullets, use a table with one rule per row instead of packing several into a long bullet. For rules that always apply, use `Rule | What to do and why` and write each rule as an instruction. Use `Scenario | Recommended action` only when the agent has to pick the row that matches its case. Use `###` subsections only when both are true: the rules are overloaded as bullets, and a table doesn't fit because they need their own example, code block or table. Give each subsection one rule, and name it with an instruction, such as "Remove the cause".
- **Common Rationalizations:** add it when agents are likely to talk themselves out of the right approach, such as skipping a reproduction, a test or a rollback. Quote the excuse the way an agent would phrase it.
- **Red Flags:** add it when violations can be seen in a diff, log or behavior. Each bullet should be something a reviewer can check.

Leave these out of the body:

- **No `## Use when` section.** Triggers go in the `description` only. A copy in the body is read only after the skill has already loaded, so it does nothing.
- **No `## Steps` section.** A skill states the outcome and the reason for it, and the agent works out the method itself. Rules that must not be missed go in the Techniques section.

### Explicit rules

An agent follows what a rule says, not what it implies. Write each rule so that two agents would act on it the same way.

- **State the action.** Say what to do, not only what to watch for. "Treat a planned destroy as a stop sign" leaves the next step open. "Don't apply it, and get approval first" doesn't.
- **Give the fallback.** Where a rule can be impossible to follow, say what to do then, such as when a bug can't be reproduced or a check can't be run. Usually that means reporting what is unverified.
- **State the scope and exceptions.** Say which code, calls or changes a rule covers, and name the cases it must not touch.
- **Put the rule in the Techniques or Patterns section.** Common Rationalizations and Red Flags support a rule and never hold the only copy of it.
- **Don't let an example stand in for a rule.** State the rule first, and add an example only to illustrate it.
- **Keep rules consistent.** Limits and conditions must match across the sections of a skill, and must not contradict another skill that covers the same decision.
- **Cover what the description promises.** Every task named in the `description` needs guidance in the body.

### Optional references

A reference holds specialized detail that only some of a skill's tasks need. Most skills don't need one, and a simple task should usually be done without opening any.

**What goes where**

- **Keep in `SKILL.md`:** any rule whose omission would make the skill unsafe or wrong, along with the main principles and common failure signs. The skill must still work if every reference is skipped or missing.
- **Move to a reference:** long examples, uncommon edge cases, decision tables, templates and specialized troubleshooting.
- **Don't split** a short skill when the link and the extra file would cost about as much as they save.

**Linking**

- Put the link in the Techniques or Patterns section, beside a short cue naming the scenario: "For a live column rename or a staged backfill, see [Safe migrations](references/safe-migrations.md)." The agent must be able to decide from the cue without opening the file. Avoid "see also" and "for more details".
- Use a relative link that stays inside the skill's folder. Keep references one level deep, and never make one depend on another.
- Never make reading a reference a required step. Agents open one when its cue matches the task, and skip it when the core is enough.

**Content**

- Use plain Markdown on one technical topic. Don't depend on a specific agent or tool.
- Don't require directory scans, a project spec, saved notes or generated project files.
- Where behavior differs between stacks, follow [Stack-dependent guidance](#stack-dependent-guidance).

**Size:** rough targets, not limits. Never cut safety guidance to meet one.

| Component | Approximate tokens |
|---|---:|
| Description | 50–100 |
| Core body | 300–600 |
| Each reference cue | 10–25 |
| Each reference | 300–1,000 |

### Stack-dependent guidance

Some decisions depend on the project's framework, runtime or database. Agents using a skill never see this file, so where a skill has such a decision, put a short version of the relevant rule in the skill itself. Don't add it to skills that have none, and don't rely on a shared discovery skill.

**What to ask of the agent**

- **Inspect only what the decision needs:** nearby code for conventions, active configuration for overrides, and existing project docs for context. Reuse what the session has already established. If a nearby example settles the question, stop there.
- **Establish the version when it matters:** use the lockfile for the resolved version and the deployment definition for the deployed one. A declared version range doesn't show what is running.
- **Handle conflicts openly:** if docs disagree with code or configuration, work out which applies to the target environment, and flag any difference that remains and affects the result.
- **Verify the specific question** in the official documentation for that version when an API is unfamiliar, a version changes, or the behavior is consequential, such as migration locks or session invalidation. An existing usage example doesn't prove that something is safe.
- **State what couldn't be verified** and how it affects the proposed change.

These are criteria, not steps. Never write them as a required sequence.

**In `SKILL.md`:** name the specific decision that varies, such as "check the client library's default timeout and built-in retries". A generic "check your stack" adds tokens without changing what an agent does. If an example only fits one stack, say which one it is for.

**In a reference:** add a `## Stack-specific considerations` section only where behavior varies between implementations. Describe the questions that matter for the topic. Leave out vendor-specific instructions, release tables and exhaustive checklists, and keep essential safety rules in `SKILL.md`. For example:

```markdown
## Stack-specific considerations

If writes must continue during the change, verify which locks the
operation takes in the deployed database version, and for how long.
```

### Exception: `using-skills`

[`skills/using-skills/SKILL.md`](../skills/using-skills/SKILL.md) is the meta skill that has an agent check each request against a table of questions, then load the skills that match. Every agent is told to read it, with or without native discovery, because one with native skill support can see the descriptions and still not load the skill that matches. It is the only skill that uses a different section after Goal and Why, instead of the optional ones:

- `## How to discover skills`: how to list, match, load and reassess, grouped into `###` subsections. It may name steps.

The `Question | Skill` table under List is the index of the bundle, with one row for every other skill. Update it when a skill is added, renamed or removed, or when its description changes what the skill is for. Write each question so that a yes means the skill applies, naming the kind of work and not only the topic. Put questions about what the user wants before questions about a technical area. Don't add a second list, a command that lists descriptions, or rules about particular skills. Sample requests belong in [`skill-flow.md`](skill-flow.md).

No other skill may add sections beyond those listed in the body table.

## Lifecycle phases

For what the phases are and why the bundle uses them, see [`lifecycle-phases.md`](lifecycle-phases.md).

Every skill belongs to exactly one phase: the one where it is used most. The phase is recorded in the table below and in the README, not in frontmatter.

| Phase | Covers | Skills |
|---|---|---|
| Define | Establishing the problem, the outcome wanted and how success will be recognized | problem-framing, brainstorming, requirements-clarification, scope-definition, spec-driven-development, behavior-driven-development |
| Plan | Splitting agreed work into deliverable pieces and learning the code it affects | task-breakdown, codebase-onboarding, explain-this |
| Design | Shaping the solution before code: architecture, interfaces, data, visuals | system-design, api-design, database-schema-design, caching-strategy, ui-design, domain-driven-design, legacy-modernization, event-driven-design |
| Build | Implementing the change | component-design, frontend-state-management, code-simplification, containerization, security-hardening, accessibility, error-handling, concurrency-control, background-jobs, external-api-integration, configuration-management, internationalization, data-privacy, infrastructure-as-code, test-driven-development, data-migration, file-management, offline-support, data-import-export, ai-integration |
| Verify | Showing the change works and finding defects | verification-before-completion, writing-tests, code-review, debugging, mistake-prevention |
| Ship | Delivering the change to users | git-workflow, ci-cd-pipeline, release-management, documentation |
| Maintain | Keeping the system healthy after release: monitoring, incidents, upkeep | observability, incident-response, disaster-recovery, dependency-management, performance-optimization |

Phases are a guide, not gates. They organize the docs, and agents choose skills by description, not by phase. A bug fix can start at Verify.

To place a new skill, ask in which phase it is used most. A skill can still load in other phases when its description matches.

### Methodology skills

Most skills cover an ability, such as designing an API. A methodology skill covers a way of working in which one artifact decides what code gets written: a failing test, an agreed example, a spec or a domain model. The bundle has four: `test-driven-development`, `behavior-driven-development`, `spec-driven-development` and `domain-driven-design`.

They follow the same layout and phase rules as any other skill, with two additions:

- **Triggers:** name the methodology, its own vocabulary, and projects that already follow it. Never trigger on a kind of task, such as "adding a feature", because that would impose a process the user didn't choose.
- **Scope:** cover what drives the work and in what order things must be true. Leave the ability itself to its own skill. For example, `test-driven-development` covers letting tests lead, and `writing-tests` covers what makes a test good.

## Writing style

- Write in plain, direct language. Descriptions use the third person ("Designs…", "Writes…").
- Keep each skill to one topic. If you need "and" to describe it, split it into two skills.
- Before adding a skill, check that no existing skill already covers its triggers.

## Checklist

- [ ] The folder is `skills/<kebab-name>/SKILL.md`, and `name` matches the folder name.
- [ ] The `description` is quoted, has no double quotes inside, starts with what the skill does in the third person, includes a "Use when…" clause, doesn't summarize the workflow, and is at most 1024 characters. It meets every criterion in [Description rules](#description-rules).
- [ ] The body has `## Goal` and `## Why`. Any optional sections (`## <Topic> Techniques`/`Patterns`, `## Common Rationalizations`, `## Red Flags`) come in that order and only where they add real value. Any `###` subsections are in Techniques/Patterns, and only because neither bullets nor a table fit.
- [ ] Every rule states an action, its scope, and a fallback where it can be impossible to follow. No rule appears only in Common Rationalizations or Red Flags, none contradicts another section or skill, and every task named in the `description` has guidance in the body.
- [ ] Running `grep -c "^## " skills/<name>/SKILL.md` prints a number from `2` to `5`.
- [ ] Any file in `references/` is linked from `SKILL.md` beside a cue that names its scenario, and the link works from the installed skill folder.
- [ ] No reference needs another reference, a specific agent or a particular tool, and the safety rules still hold if every reference is skipped.
- [ ] Where a decision depends on the stack, the skill says what to inspect or verify for that decision only, and to state what couldn't be verified. Any `## Stack-specific considerations` section is in a reference, not in `SKILL.md`.
- [ ] The skill belongs to exactly one phase, and is listed under it in the [Lifecycle phases](#lifecycle-phases) table and in the README table.
- [ ] The skill has exactly one row in the `Question | Skill` table in [`using-skills`](../skills/using-skills/SKILL.md), and its question agrees with the `description`.
- [ ] The skill has at least one scenario in [`skill-testing.md`](skill-testing.md#scenarios).
- [ ] The `description` is on one line: running `grep -L '^description: ".*"$' skills/*/SKILL.md` prints nothing.

## Example

See [`skills/debugging/SKILL.md`](../skills/debugging/SKILL.md).
