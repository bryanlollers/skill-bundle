# Skill Bundle

Agent-agnostic skills that teach AI coding agents how to approach common software engineering tasks. Each skill is a folder with a `SKILL.md`, and some include reference files and small scripts (Python 3, standard library only) that the agent uses only when needed.

## Install

Copy the whole folders from `skills/`, not just the `SKILL.md` files, to wherever your agent loads skills from.

- **Agents with native skill support** load a skill on their own when your request matches its `description`. For example, Claude Code reads skills from `.claude/skills/` in a project or from `~/.claude/skills/`. Check your agent's documentation for its skills folder.
- **Agents without native skill support:** tell the agent, for example in its instruction or rules file, to read `using-skills/SKILL.md` first. That skill indexes every other skill and explains how to load one by reading its file.

## Skills

| Phase | Skill | Purpose |
|---|---|---|
| Meta | [using-skills](skills/using-skills/SKILL.md) | Sends agents to the right skill when it's unclear which one applies, or when the harness can't discover skills on its own |
| Plan | [requirements-clarification](skills/requirements-clarification/SKILL.md) | Turn vague requests into acceptance criteria |
| Plan | [task-breakdown](skills/task-breakdown/SKILL.md) | Split work into small tasks that ship on their own, with estimates |
| Plan | [codebase-onboarding](skills/codebase-onboarding/SKILL.md) | Understand an unfamiliar codebase before changing it |
| Plan | [project-spec](skills/project-spec/SKILL.md) | Save the project's stack and confirmed docs lookups for later sessions |
| Design | [system-design](skills/system-design/SKILL.md) | Scalable, reliable architectures with the trade-offs spelled out |
| Design | [api-design](skills/api-design/SKILL.md) | Consistent REST and RPC APIs that can be versioned |
| Design | [database-schema-design](skills/database-schema-design/SKILL.md) | Schemas, indexes and safe migrations |
| Design | [ui-design](skills/ui-design/SKILL.md) | Consistent, responsive visuals built on design tokens |
| Build | [component-design](skills/component-design/SKILL.md) | Reusable components with small APIs that handle every state |
| Build | [frontend-state-management](skills/frontend-state-management/SKILL.md) | Where UI state should live, and how to keep rendering fast |
| Build | [refactoring](skills/refactoring/SKILL.md) | Improve structure in small steps without changing behavior |
| Build | [containerization](skills/containerization/SKILL.md) | Small, secure, reproducible container images |
| Build | [security-hardening](skills/security-hardening/SKILL.md) | Fix OWASP Top 10 vulnerabilities and handle secrets safely |
| Build | [accessibility](skills/accessibility/SKILL.md) | Usable with keyboard, screen reader and zoom, meeting WCAG 2.2 AA |
| Build | [error-handling](skills/error-handling/SKILL.md) | Recover from failures or report them clearly, with safe retries and timeouts |
| Build | [configuration-management](skills/configuration-management/SKILL.md) | Validated config and feature flags kept out of code |
| Build | [internationalization](skills/internationalization/SKILL.md) | UI text, dates and layouts that work in any language |
| Build | [data-privacy](skills/data-privacy/SKILL.md) | Collect, protect, retain and delete personal data properly |
| Build | [infrastructure-as-code](skills/infrastructure-as-code/SKILL.md) | Reviewed, repeatable cloud infrastructure |
| Verify | [writing-tests](skills/writing-tests/SKILL.md) | Fast, reliable tests that cover edge cases |
| Verify | [code-review](skills/code-review/SKILL.md) | Find bugs and security issues in a diff, ranked by severity with fixes |
| Verify | [ai-code-cleanup](skills/ai-code-cleanup/SKILL.md) | Strip the padding and invented APIs from AI-generated code |
| Verify | [debugging](skills/debugging/SKILL.md) | Reproduce a bug and fix its root cause |
| Verify | [mistake-prevention](skills/mistake-prevention/SKILL.md) | Turn agent mistakes into checks so they don't repeat |
| Ship | [git-workflow](skills/git-workflow/SKILL.md) | Branches, one change per commit, clear PRs |
| Ship | [ci-cd-pipeline](skills/ci-cd-pipeline/SKILL.md) | Automated build, test and deploy |
| Ship | [release-management](skills/release-management/SKILL.md) | Versions, changelogs and deprecations users can rely on |
| Ship | [documentation](skills/documentation/SKILL.md) | READMEs, docstrings and decision records |
| Maintain | [observability](skills/observability/SKILL.md) | Logs, metrics, traces and alerts that are worth acting on |
| Maintain | [incident-response](skills/incident-response/SKILL.md) | Fix the outage first, then write a blameless postmortem |
| Maintain | [dependency-management](skills/dependency-management/SKILL.md) | Keep dependencies pinned, current, minimal and safe |
| Maintain | [performance-optimization](skills/performance-optimization/SKILL.md) | Profile first, then fix what's actually slow |

## Contributing

Read [references/skill-anatomy.md](references/skill-anatomy.md) before you add or edit a skill. When you add a skill, also add a row for it to the skills table above under the appropriate phase.
