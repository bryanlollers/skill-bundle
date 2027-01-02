# Skill Bundle

Agent-agnostic skills that teach AI coding agents how to approach common software engineering tasks. Each skill is a folder with a `SKILL.md`. Some also have a `references/` folder with detail the agent opens only when a task needs it.

## Install

1. **Copy the skills.** Copy the whole folders from `skills/`, including any `references/` inside them, to wherever your agent loads skills from. For example, Claude Code reads skills from `.claude/skills/` in a project or from `~/.claude/skills/`. Check your agent's documentation for its skills folder.
2. **Tell your agent to use them.** Add this line to the instruction or rules file your agent always loads, such as `AGENTS.md` or `CLAUDE.md`, with the path to your skills folder:

   ```text
   Before any software task, read `<skills folder>/using-skills/SKILL.md` if you haven't already, and follow it.
   ```

Add the line even if your agent supports skills natively. An agent can see every skill's `description` and still not load the one that matches. The `using-skills` skill has it check each request against a table of questions and read the skills that fit before it starts work.

## Skills

For sample requests and the skills they lead to, see [docs/skill-flow.md](docs/skill-flow.md). For what the phases mean and why the bundle uses them, see [docs/lifecycle-phases.md](docs/lifecycle-phases.md).

| Phase | Skill | Purpose |
|---|---|---|
| Meta | [using-skills](skills/using-skills/SKILL.md) | Finds and loads the skills that match each request, from a table of questions |
| Define | [problem-framing](skills/problem-framing/SKILL.md) | Agree on who has the problem and what better looks like, before choosing a feature |
| Define | [brainstorming](skills/brainstorming/SKILL.md) | Compare truly different ways to reach a goal |
| Define | [requirements-clarification](skills/requirements-clarification/SKILL.md) | Settle what a feature should do and how to check it |
| Define | [scope-definition](skills/scope-definition/SKILL.md) | Choose the smallest useful first release, and what can wait |
| Define | [spec-driven-development](skills/spec-driven-development/SKILL.md) | Build from an agreed spec, and keep the two in step |
| Define | [behavior-driven-development](skills/behavior-driven-development/SKILL.md) | Agree on examples in business language, and build from them |
| Plan | [task-breakdown](skills/task-breakdown/SKILL.md) | Split work into small tasks that ship on their own, with estimates |
| Plan | [codebase-onboarding](skills/codebase-onboarding/SKILL.md) | Set up and learn an unfamiliar codebase before changing it |
| Plan | [explain-this](skills/explain-this/SKILL.md) | Explain how the project works, in plain or engineering terms |
| Design | [system-design](skills/system-design/SKILL.md) | Scalable, reliable architectures with the trade-offs spelled out |
| Design | [api-design](skills/api-design/SKILL.md) | Consistent REST and RPC APIs that can be versioned |
| Design | [database-schema-design](skills/database-schema-design/SKILL.md) | Schemas, indexes and safe migrations |
| Design | [caching-strategy](skills/caching-strategy/SKILL.md) | Caches that keep users' data separate, fresh enough and safe to miss |
| Design | [ui-design](skills/ui-design/SKILL.md) | Consistent, responsive visuals built on design tokens |
| Design | [domain-driven-design](skills/domain-driven-design/SKILL.md) | Shape code around the business's language, boundaries and rules |
| Design | [legacy-modernization](skills/legacy-modernization/SKILL.md) | Replace a working system in stages, with a way back at each one |
| Design | [event-driven-design](skills/event-driven-design/SKILL.md) | Business events with clear contracts that consumers can process independently |
| Build | [component-design](skills/component-design/SKILL.md) | Reusable components with small APIs that handle every state |
| Build | [frontend-state-management](skills/frontend-state-management/SKILL.md) | Where UI state should live, and how to keep rendering fast |
| Build | [code-simplification](skills/code-simplification/SKILL.md) | Make code simpler, and strip the padding from generated code, without changing behavior |
| Build | [containerization](skills/containerization/SKILL.md) | Small, secure, reproducible container images |
| Build | [security-hardening](skills/security-hardening/SKILL.md) | Fix OWASP Top 10 vulnerabilities and handle secrets safely |
| Build | [accessibility](skills/accessibility/SKILL.md) | Usable with keyboard, screen reader and zoom, meeting WCAG 2.2 AA |
| Build | [error-handling](skills/error-handling/SKILL.md) | Recover from failures or report them clearly, with safe retries and timeouts |
| Build | [concurrency-control](skills/concurrency-control/SKILL.md) | Keep data correct when requests overlap |
| Build | [background-jobs](skills/background-jobs/SKILL.md) | Workers and scheduled jobs that survive duplicates, crashes and replays |
| Build | [external-api-integration](skills/external-api-integration/SKILL.md) | Third-party syncs and webhooks that are complete, verified and resumable |
| Build | [configuration-management](skills/configuration-management/SKILL.md) | Validated config and feature flags kept out of code |
| Build | [internationalization](skills/internationalization/SKILL.md) | UI text, dates and layouts that work in any language |
| Build | [data-privacy](skills/data-privacy/SKILL.md) | Collect, protect, retain and delete personal data properly |
| Build | [infrastructure-as-code](skills/infrastructure-as-code/SKILL.md) | Reviewed, repeatable cloud infrastructure |
| Build | [test-driven-development](skills/test-driven-development/SKILL.md) | Let a failing test drive each new behavior |
| Build | [data-migration](skills/data-migration/SKILL.md) | Move records to a new system, and prove they match before switching |
| Build | [file-management](skills/file-management/SKILL.md) | Uploads and downloads that stay private and survive failed replacements |
| Build | [offline-support](skills/offline-support/SKILL.md) | Keep edits made offline, and sync them without losing anyone's work |
| Build | [data-import-export](skills/data-import-export/SKILL.md) | File imports and exports with row-level errors and safe retries |
| Build | [ai-integration](skills/ai-integration/SKILL.md) | Model calls with validated output, limits and a planned failure path |
| Verify | [verification-before-completion](skills/verification-before-completion/SKILL.md) | Check finished work against its acceptance criteria, with evidence |
| Verify | [writing-tests](skills/writing-tests/SKILL.md) | Fast, reliable tests that cover edge cases, and test plans based on risk |
| Verify | [code-review](skills/code-review/SKILL.md) | Find bugs and security issues in a diff, ranked by severity with fixes |
| Verify | [debugging](skills/debugging/SKILL.md) | Reproduce a bug and fix its root cause |
| Verify | [mistake-prevention](skills/mistake-prevention/SKILL.md) | Turn agent mistakes into checks so they don't repeat |
| Ship | [git-workflow](skills/git-workflow/SKILL.md) | Branches, one change per commit, clear PRs |
| Ship | [ci-cd-pipeline](skills/ci-cd-pipeline/SKILL.md) | Automated build, test and deploy |
| Ship | [release-management](skills/release-management/SKILL.md) | Versions, changelogs and deprecations users can rely on |
| Ship | [documentation](skills/documentation/SKILL.md) | READMEs, docstrings and decision records |
| Maintain | [observability](skills/observability/SKILL.md) | Logs, metrics, traces and alerts that are worth acting on |
| Maintain | [incident-response](skills/incident-response/SKILL.md) | Fix the outage first, then write a blameless postmortem |
| Maintain | [disaster-recovery](skills/disaster-recovery/SKILL.md) | Agree on downtime and data loss limits, then prove them with a restore drill |
| Maintain | [dependency-management](skills/dependency-management/SKILL.md) | Keep dependencies pinned, current, minimal and safe |
| Maintain | [performance-optimization](skills/performance-optimization/SKILL.md) | Profile first, then fix what's actually slow |

## Contributing

See [Evaluating the bundle](evals/README.md) for opt-in structural checks, routing and behavior cases, and comparisons across versions or models.

Read [docs/skill-anatomy.md](docs/skill-anatomy.md) before you add or edit a skill. When you add a skill, also add a row for it to the skills table above under the appropriate phase.
