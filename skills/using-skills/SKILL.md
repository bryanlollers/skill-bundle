---
name: using-skills
description: "Routes software engineering requests to the right engineering skill through an index of those skills. Use when it is unclear which engineering skill applies, when several seem to fit, at the start of a multi-part software task before choosing an approach, or when the agent has no built-in way to load skills and must find them by reading their files. Read this skill first when browsing skill folders by hand."
---

# Using Skills

## Goal
Pick the one to three skills that best fit the current request, load them, and work from their guidance. If no skill fits, go ahead without one and say so.

## Why
Skills only help when the right one is loaded. Native discovery relies on matching descriptions and can miss ambiguous requests, and some agents can't discover skills at all. One index of every skill makes choosing a skill reliable and keeps agents from guessing or inventing skill names.

## How to route
1. Name the request's main concern. If the request is in everyday language, put it in engineering terms first, for example "two people grabbed the same slot" is a race condition. If it could mean several things, start with `requirements-clarification`. Then find the rows in the **Skill index** whose cues match it.
2. Check for a second concern inside the task. Adding a package, handling personal data or changing production records each needs its own skill, even when it is one small step of something else. For example, adding PDF export with a new library needs `dependency-management` as well as the skill for the feature.
3. Check whether a methodology applies. `spec-driven-development`, `behavior-driven-development`, `domain-driven-design` and `test-driven-development` set what drives the work, so load one alongside the skill for the topic. Do this only when the user asks for that way of working or the project's docs say it follows it. Decide from the request and those docs before opening the skill, and leave it closed otherwise. Needing tests isn't a request for test-driven development: use `writing-tests`.
4. Go through the lifecycle phases in order (**Plan → Design → Build → Verify → Ship → Maintain**), but only the ones the request needs. A bug fix can start at Verify with `debugging`, and a Dockerfile tweak needs only Build.
5. A skill's phase is where it is used most, not the only place it can load. Pick any skill whose cues match, whatever the current phase, for example `security-hardening` during a code review in Verify.
6. Load each chosen skill before you answer or change anything, including for questions, reviews, investigations and plans, even when the task looks simple. The index only helps you choose and holds no guidance itself, so reading it doesn't count as using a skill. Already knowing the answer, being in a hurry, or seeing the task as routine is no reason to skip a match: the skill holds checks that are easy to miss. To load a skill, use the agent's built-in skill loading if it has one, otherwise read `<name>/SKILL.md` in the folder next to this skill (the index links are relative to this file) with a file-read tool. Read the skill before deciding on its references, and open one only when its cue matches the task.
7. Load at most three skills per phase, the most specific first.
8. If nothing in the index fits, go ahead without a skill and tell the user that no skill applied.
9. Only use skill names from the index. Never invent one.

## Skill index
| Phase | Skill | Pick when |
|---|---|---|
| Plan | [requirements-clarification](../requirements-clarification/SKILL.md) | Vague requests, ideas in everyday language, 'I'm not technical', user stories, acceptance criteria |
| Plan | [task-breakdown](../task-breakdown/SKILL.md) | Splitting work into tickets, estimates, implementation plans |
| Plan | [codebase-onboarding](../codebase-onboarding/SKILL.md) | Unfamiliar repo, 'where is X implemented', learning conventions |
| Plan | [spec-driven-development](../spec-driven-development/SKILL.md) | SDD, 'spec first', contract-first, implementing from a spec, projects whose code follows maintained specs |
| Plan | [behavior-driven-development](../behavior-driven-development/SKILL.md) | BDD, Given/When/Then, Gherkin, feature files, example mapping |
| Design | [system-design](../system-design/SKILL.md) | Architecture, design docs, scaling a service |
| Design | [api-design](../api-design/SKILL.md) | New or changed endpoints, OpenAPI, error formats, versioning |
| Design | [database-schema-design](../database-schema-design/SKILL.md) | Tables, indexes, slow queries, migrations, data integrity, one-off production data fixes and deletes, what a database version supports |
| Design | [caching-strategy](../caching-strategy/SKILL.md) | 'Can we cache this?', Redis, CDN, TTLs, invalidation, stale or leaked cached data on the server |
| Design | [ui-design](../ui-design/SKILL.md) | Layout, styling, CSS, responsive design, "make it look better" |
| Design | [domain-driven-design](../domain-driven-design/SKILL.md) | DDD, domain modeling, bounded contexts, aggregates, ubiquitous language |
| Build | [component-design](../component-design/SKILL.md) | Reusable components, props APIs, forms, Storybook |
| Build | [frontend-state-management](../frontend-state-management/SKILL.md) | Where state lives, re-renders, stores, stale UI data |
| Build | [refactoring](../refactoring/SKILL.md) | Cleaning up or restructuring code without changing behavior |
| Build | [containerization](../containerization/SKILL.md) | Dockerfiles, compose files, image size, containers |
| Build | [security-hardening](../security-hardening/SKILL.md) | Security review, input handling, file uploads, auth, sign-in sessions and cookies (also after a framework upgrade), secrets, OWASP, CVEs |
| Build | [accessibility](../accessibility/SKILL.md) | WCAG, ARIA, keyboard navigation, screen readers, contrast |
| Build | [error-handling](../error-handling/SKILL.md) | Exceptions, try/catch, retries, timeouts, error messages |
| Build | [concurrency-control](../concurrency-control/SKILL.md) | Race conditions, double booking, overselling, lost updates, locks, isolation levels |
| Build | [background-jobs](../background-jobs/SKILL.md) | Queues, workers, cron jobs, jobs that run twice or get lost, dead-letter queues |
| Build | [external-api-integration](../external-api-integration/SKILL.md) | Syncing with a provider, incoming webhooks, pagination, rate limits, quotas, missing synced records |
| Build | [configuration-management](../configuration-management/SKILL.md) | Settings, env vars, .env files, feature flags |
| Build | [internationalization](../internationalization/SKILL.md) | Translations, locales, date and number formats, right-to-left |
| Build | [data-privacy](../data-privacy/SKILL.md) | PII, GDPR, consent, retention, export and deletion requests |
| Build | [infrastructure-as-code](../infrastructure-as-code/SKILL.md) | Terraform, cloud resources, IAM, infrastructure drift |
| Build | [test-driven-development](../test-driven-development/SKILL.md) | Only when the user or the project's docs ask for TDD, red-green-refactor or test-first work. For other tests, use `writing-tests` |
| Verify | [verification-before-completion](../verification-before-completion/SKILL.md) | 'Is this done?', 'ready to ship?', evidence that requirements are met |
| Verify | [writing-tests](../writing-tests/SKILL.md) | Adding tests, coverage, regression test for a fix, 'what should we test', test plan |
| Verify | [code-review](../code-review/SKILL.md) | Reviewing a diff, patch or PR, "review this", "check this code" |
| Verify | [ai-code-cleanup](../ai-code-cleanup/SKILL.md) | 'AI slop', 'unslop', tidying generated code, over-commented or padded code |
| Verify | [debugging](../debugging/SKILL.md) | Crash, wrong result, failing test, stack trace |
| Verify | [mistake-prevention](../mistake-prevention/SKILL.md) | User corrections, repeated mistakes, 'don't let this happen again' |
| Ship | [git-workflow](../git-workflow/SKILL.md) | Branches, commits, PRs, merge conflicts |
| Ship | [ci-cd-pipeline](../ci-cd-pipeline/SKILL.md) | Build, test, or deploy automation, GitHub Actions |
| Ship | [release-management](../release-management/SKILL.md) | Version bumps, semver, changelogs, release notes, deprecations |
| Ship | [documentation](../documentation/SKILL.md) | READMEs, docstrings, guides, ADRs |
| Maintain | [observability](../observability/SKILL.md) | Logging, metrics, tracing, SLOs, alerts |
| Maintain | [incident-response](../incident-response/SKILL.md) | Production outage, pages, leaked credentials, suspected intrusion, postmortems |
| Maintain | [disaster-recovery](../disaster-recovery/SKILL.md) | Backups, restore drills, failover plans, RPO/RTO, 'can we recover if we lose the database?' |
| Maintain | [dependency-management](../dependency-management/SKILL.md) | Adding, upgrading, or removing packages, including any changed line in a package list such as `requirements.txt` or `package.json` within another task, lockfiles, vulnerable packages |
| Maintain | [performance-optimization](../performance-optimization/SKILL.md) | Slow code, latency, memory or CPU use, profiling, load testing |
