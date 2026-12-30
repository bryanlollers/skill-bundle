# Optional skill references implementation plan

**Status** — Proposed for implementation. Baseline is release `v0.1.0` (commit `a231e33`).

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
| Bundled reference | Open when its cue matches a decision or unresolved question in the current task. Skip it when the core guidance is sufficient. |
| External documentation | Consult relevant official sources when correctness depends on an unresolved implementation detail, such as version-specific behavior. Flag material uncertainty if it cannot be verified. |

These are selection criteria, not a required sequence. Stop when the task's decisions are covered. Do not require a directory scan, topic inventory, central registry, project spec, persistent cache, freshness tracking, or generated project files.

## Implementation

1. **Update the authoring guide.** In `references/skill-anatomy.md`, document optional `skills/<skill-name>/references/<topic>.md` files and add the checks below. Reconcile any later instructions that make lookups or saved notes mandatory. Keep the release's required sections and optional section order.
2. **Define the content boundary.** Keep any rule whose omission would make the skill unsafe or fundamentally incorrect in the core. Move lengthy examples, uncommon edge cases, decision tables, and specialized troubleshooting into focused references. Leave short skills alone when splitting them offers little benefit.
3. **Add conditional links.** Put a short scenario cue beside each relative link in the existing Techniques or Patterns section. Make the cue specific enough to decide without opening the file. Keep references one level deep, within the skill, and independent of other references. Organize by technical topic. Avoid product-specific instructions and tool dependencies.
4. **Pilot with database schema design.** Compare against `git show v0.1.0:skills/database-schema-design/SKILL.md`. Retain compatibility and migration safety principles. Move the detailed column rename example into a stack-neutral safe migrations reference. Add other references only where there is useful specialized material.
5. **Validate the pilot before expanding.** Run the scenarios below and record actual files opened where observable. Refine ambiguous cues. Apply the pattern selectively to other skills and align the README with the final layout. Keep routing unchanged.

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

Compare the total text loaded for the same tasks before and after the pilot. Include link cues and any references actually opened. Report simple and complex cases separately. A complex task may need several references.

## Acceptance scenarios

| Task | Expected behavior |
|---|---|
| Design a straightforward new table | Core guidance is sufficient. No references opened. |
| Plan a live column rename while two application versions run | Read safe migrations for the detailed rollout. Skip unrelated references. |
| Investigate a slow query without a schema rollout | Skip safe migrations. Use indexing guidance only if needed and available. |
| Confirm whether a specific database version supports an operation | Consult official documentation if available evidence is insufficient. Avoid guessing. |
| Use a skill installed by itself with no reference files | Essential rules remain available. Disclose any unresolved detail that affects the result. |

## Completion checklist

- [ ] Each changed skill passes the repository's skill anatomy checklist.
- [ ] All bundled references have a conditional link that resolves from the installed skill folder.
- [ ] No reference requires another reference, a specific agent, or a particular tool.
- [ ] Core safety rules remain usable when all references are skipped.
- [ ] Acceptance scenarios show selective loading without mandatory project writes.
- [ ] The skill index and README agree. Run the repository's index check if available on the target branch.
- [ ] Summarize changed skills, observed context use, and any scenarios that could not be verified.
