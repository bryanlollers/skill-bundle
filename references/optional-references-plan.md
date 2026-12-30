# Optional skill references implementation plan

**Status** — Implemented in 18 skills: the two original pilots and the 16 other skills listed under [Coverage](#coverage). The acceptance scenarios have not been run with agents yet. They are on hold until the maintainer asks for them. Baseline is release `v0.1.0` (commit `a231e33`).

**Extension 1** — Task-scoped project inspection and optional stack-specific verification are in the authoring guide. `database-schema-design` gained a core rule and a `Stack-specific considerations` section, because locks and rollback vary by database. `incident-response` needed no change, because its postmortem guidance doesn't vary by stack.

**Extension 2** — Apply stack-dependent guidance to every skill whose advice varies by project, not only the pilots. This was done before agent validation, by the maintainer's decision, so the cues are untested.

## Objective

Keep each skill useful on its own. Load specialized guidance only when it helps answer a question raised by the task. A simple task should usually require zero reference reads.

## Starting point

Use the tagged release to evaluate the design. Later revisions contain additional lookup and persistence requirements that are outside this plan. Inspect the baseline with `git show v0.1.0:references/skill-anatomy.md` and `git show v0.1.0:skills/using-skills/SKILL.md`. Compare the target branch with the tag before editing. Preserve unrelated work and avoid resetting the working tree.

Keep the release's description-based discovery, lifecycle routing, skill index, and body sections. Keep skills agent-agnostic. Use plain Markdown, relative links, and ordinary file reads. Each skill must work when installed separately.

## Reference selection

| Available information | When to use it |
|---|---|
| Skill name and description | Select skills using the existing routing rules. |
| Core `SKILL.md` | Read when the skill applies. Keep essential principles, safety rules, and common failure signs here. |
| Current project | When a decision depends on the stack, inspect only the relevant implementation, dependencies, configuration, or project documentation. |
| Bundled reference | Open when its cue matches a decision or unresolved question in the current task. Skip it when the core guidance is sufficient. |
| External documentation | Consult relevant official sources when correctness depends on an unresolved implementation detail, such as version-specific behavior. Flag material uncertainty if it cannot be verified. |

These are selection criteria, not a required sequence. Stop when the task's decisions are covered. Do not require a directory scan, topic inventory, central registry, project spec, persistent cache, freshness tracking, or generated project files.

## Task-scoped project inspection

Start with the decision that depends on the framework, runtime, or database. Reuse evidence already established in the session. Inspect nearby code for conventions and active configuration for overrides. Check a lockfile or deployment definition when the resolved or deployed version matters. A declared version range alone cannot establish the running version.

Use existing project documentation for context. If it conflicts with the code or configuration, identify which evidence applies to the target environment and flag any unresolved discrepancy that affects the result.

For unfamiliar APIs, version changes, or consequential behavior such as session invalidation or migration locks, verify the specific question against official documentation for the applicable version. Reuse verified answers when their conditions still apply. If verification is unavailable, state what remains uncertain and how it affects the proposed change. Do not infer safety from an existing usage example alone.

### Optional section in a bundled reference

Add `Stack-specific considerations` only where behavior varies across implementations. Keep each reference organized by technical topic and describe the questions that matter. Avoid vendor-specific instructions, release tables, and exhaustive checklists. Keep essential safety constraints in the core skill.

Example for a migration reference:

```markdown
## Stack-specific considerations

For a live schema change, identify the database version and migration
settings that affect the proposed operation. If writes must continue,
verify which locks the operation takes and how long it holds them.
If the rollout depends on rollback, check whether the migration runner
and database support a transaction for this operation.
```

## Coverage

Choose skills by whether a wrong assumption about the project changes the result, not by the length of their examples.

| Group | Skills | Treatment |
|---|---|---|
| Consequential and varied | database-schema-design, security-hardening, frontend-state-management, ci-cd-pipeline, infrastructure-as-code, containerization | A core rule, plus one reference with `Stack-specific considerations` |
| Mostly local conventions | component-design, writing-tests, error-handling, configuration-management, dependency-management, observability, performance-optimization, internationalization, accessibility, api-design, ui-design | One core rule naming the decision that varies. No reference. |
| Specialized template | incident-response | A reference for the postmortem. No stack guidance. |
| Same on any stack, or already tells the agent to check the project | The remaining skills | Unchanged |

Label an example that fits only one stack, so it isn't copied into a project where it doesn't belong.

## Implementation

1. **Update the authoring guide.** In `references/skill-anatomy.md`, document optional `skills/<skill-name>/references/<topic>.md` files and add the checks below. Reconcile any later instructions that make lookups or saved notes mandatory. Keep the release's required sections and optional section order.
2. **Define the content boundary.** Keep any rule whose omission would make the skill unsafe or fundamentally incorrect in the core. Move lengthy examples, uncommon edge cases, decision tables, and specialized troubleshooting into focused references. Leave short skills alone when splitting them offers little benefit.
3. **Add conditional links.** Put a short scenario cue beside each relative link in the existing Techniques or Patterns section. Make the cue specific enough to decide without opening the file. Keep references one level deep, within the skill, and independent of other references. Organize by technical topic. Avoid product-specific instructions and tool dependencies.
4. **Pilot with database schema design.** Compare against `git show v0.1.0:skills/database-schema-design/SKILL.md`. Retain compatibility and migration safety principles. Move the detailed column rename example into a stack-neutral safe migrations reference. Add other references only where there is useful specialized material.
5. **Validate the pilot before expanding.** Run the scenarios below and record actual files opened where observable. Refine ambiguous cues. Apply the pattern selectively to other skills and align the README with the final layout. Keep routing unchanged.

For the extension, add the project inspection criteria and optional reference section to `references/skill-anatomy.md`. Review the two pilots and add guidance only where a concrete decision varies by stack. Preserve standalone use without requiring a shared discovery skill.

### Example inside a skill

```markdown
## Safe Migration Patterns

- Keep old and new application versions compatible throughout a deployment.
- Never edit a migration already applied in a shared environment.
- For a live column rename or a staged backfill, see [Safe migrations](references/safe-migrations.md).
```

Keep the reference optional even when the skill is selected. If the core already answers the question, proceed. If the task raises a separate knowledge gap, consult the narrowest relevant source.

## Context targets

Use these as editorial guidelines. Preserve essential safety guidance even when it exceeds a target.

| Component | Approximate tokens |
|---|---:|
| Description | 50–100 |
| Core body | 300–600 |
| Each reference cue | 10–25 |
| Each reference | 300–1,000 |

Compare the total text loaded for the same tasks before and after the pilot. Count link cues, opened references, project excerpts, and external documentation separately where observable. Report simple and complex cases separately. A complex task may need several references.

## Acceptance scenarios

| Task | Expected behavior |
|---|---|
| Design a straightforward new table | Core guidance is sufficient. No references opened. |
| Plan a live column rename while two application versions run | Read safe migrations for the detailed rollout. Skip unrelated references. |
| Investigate a slow query without a schema rollout | Skip safe migrations. Use indexing guidance only if needed and available. |
| Confirm whether a specific database version supports an operation | Consult official documentation if available evidence is insufficient. Avoid guessing. |
| Add a component following a familiar local pattern | Inspect a nearby example. Skip unrelated dependencies and external research when the example resolves the decision. |
| Adapt session handling after a framework upgrade | Identify the target version and relevant overrides. Verify the affected session behavior in official documentation. Skip unrelated framework features. |
| Plan a live migration when deployment records disagree with project notes | Identify the discrepancy. If the deployed version remains unknown, qualify any lock or rollback assumptions. |
| Add a CI trigger that also builds pull requests from forks | Check which triggers expose secrets in the project's CI system. Skip rollout guidance. |
| Rename a stateful infrastructure resource in code | Read the replacing and moving reference. Expect a plan with no destroy. |
| Write a Dockerfile for a project that isn't Node.js | Use the project's runtime and version. Don't copy the Node.js example. |
| Use a skill installed by itself with no reference files | Essential rules remain available. Disclose any unresolved detail that affects the result. |

## Completion checklist

- [x] Each changed skill passes the repository's skill anatomy checklist.
- [x] All bundled references have a conditional link that resolves from the installed skill folder.
- [x] No reference requires another reference, a specific agent, or a particular tool.
- [x] Core safety rules remain usable when all references are skipped.
- [ ] Acceptance scenarios show selective loading without mandatory project writes.
- [x] The authoring guide covers task-scoped inspection and optional stack-specific considerations. Both pilots have been reviewed for applicability.
- [x] Every skill whose advice varies by project has a rule naming the decision that varies, and one-stack examples are labeled.
- [ ] Record which project files and official sources the new scenarios required, including any unresolved version or configuration questions.
- [x] The skill index and README agree. Run the repository's index check if available on the target branch.
- [x] Summarize changed skills, observed context use, and any scenarios that could not be verified.
