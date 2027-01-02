---
name: using-skills
description: "Finds and loads the skills that apply to a software request. Use when starting any software task, when deciding which skill to load, or when a task reveals new work or risks."
---

# Using Skills

## Goal
Choose the skills that fit the request from the table below, load them, and work from their guidance.

## Why
A skill that is never loaded can't help, and work is often started without the one that matches, even when its description is in view. Checking each request against one table of questions prevents that.

## How to discover skills

### List
Answer the questions for the request before you read or change the project, however small the request looks. Each yes is a candidate, and the rules under Match decide which candidates to load. Near the top are the questions that settle what kind of help the user wants, so answer those first.

| Question | Skill |
|---|---|
| Is production down, degraded or throwing errors right now, is a leak or intrusion suspected, or is a postmortem needed? | `incident-response` |
| Is something broken or giving a wrong result, with no known cause and no live production failure to contain first? | `debugging` |
| Does the user only want to understand how or why something works, with nothing to fix, change or assess? | `explain-this` |
| Does the user want to find where something is implemented, or get set up in an unfamiliar codebase? | `codebase-onboarding` |
| Is there only a broad goal, with no specific difficulty or feature named, or can't the user say what a proposed solution is for? | `problem-framing` |
| Could a requested behavior reasonably mean different things that lead to different results, or does it need user stories or acceptance criteria? | `requirements-clarification` |
| Are the goal and the difficulty clear, and the user wants ideas or alternatives? | `brainstorming` |
| Are the candidate features known, but not which ones belong in the first release? | `scope-definition` |
| Does agreed work need splitting into tasks or tickets, or estimating? | `task-breakdown` |
| Should code, a diff or a pull request be reviewed for defects in general, with findings reported? | `code-review` |
| Must finished work be judged complete or ready to ship, or handed over against agreed requirements? | `verification-before-completion` |
| Did the agent make a mistake, or get corrected for one, that could happen again? | `mistake-prevention` |
| Does the user or project ask for tests written before the code? | `test-driven-development` |
| Does the user or project ask for BDD, Gherkin or Given/When/Then scenarios? | `behavior-driven-development` |
| Does the user or project ask for code that follows a maintained spec? | `spec-driven-development` |
| Does the user or project ask for DDD, bounded contexts or aggregates? | `domain-driven-design` |
| Is an architecture being decided, such as for a new service, for how parts connect, or for load the current one can't meet? | `system-design` |
| Is a working system, framework or platform being replaced, retired or split up? | `legacy-modernization` |
| Is the contract of an API this project exposes being designed, reviewed or changed? | `api-design` |
| Should several parts of a system react independently to a business event, or is such an event's contract being changed? | `event-driven-design` |
| Is a table, index, query or schema migration being written, changed or optimized, or production data corrected? | `database-schema-design` |
| Are existing records moving to a different system or data store? | `data-migration` |
| Is an import from or export to a file, such as a CSV or spreadsheet, being built or fixed? | `data-import-export` |
| Is a feature that calls a language or other AI model being built or fixed? | `ai-integration` |
| Is a sync with a third-party API, or a receiver for its webhooks, being built or fixed? | `external-api-integration` |
| Is a queue, worker, scheduled task or other background work being built or fixed? | `background-jobs` |
| Could two requests or processes acting at once break the data or rule being worked on? | `concurrency-control` |
| Is caching on the server being considered or changed, or is a server-side cache known to serve stale or wrong data? | `caching-strategy` |
| Is upload, storage, replacement, download or deletion of files the app keeps being built or changed? | `file-management` |
| Is the app being made to work, or keep edits, without a connection? | `offline-support` |
| Are retries, timeouts or the handling of expected failures being added or changed? | `error-handling` |
| Does the change affect untrusted input, sign-in, permissions, uploads or secrets, or should the app's security be assessed or a weakness in it fixed? | `security-hardening` |
| Does the change collect, store, log, share, export or delete personal data, or is privacy compliance in question? | `data-privacy` |
| Is a setting, environment variable or feature flag added, changed or removed? | `configuration-management` |
| Is a UI component's structure, behavior or reuse being designed? | `component-design` |
| Is the question where UI state lives, or why the UI re-renders too often or keeps old data after a change? | `frontend-state-management` |
| Is the layout, styling or responsiveness of a screen being designed or fixed? | `ui-design` |
| Is an interface being built, fixed or audited for keyboard, screen reader, zoom or contrast, or is a custom control being built or fixed? | `accessibility` |
| Is an interface being prepared for another language or region, or are its dates, numbers, currencies or plurals wrong for one? | `internationalization` |
| Should working code be made simpler or restructured, without changing its behavior? | `code-simplification` |
| Are automated tests being added or planned, with no request to write them before the code? | `writing-tests` |
| Is something other than one known database query too slow or using too much memory or CPU, or is a load test needed? | `performance-optimization` |
| Is a package being added, upgraded, removed or checked for safety, or is one outdated or vulnerable? | `dependency-management` |
| Is a container image or compose setup being built or fixed? | `containerization` |
| Are cloud resources being defined or changed? | `infrastructure-as-code` |
| Is an automated build, test or deployment pipeline being built or fixed? | `ci-cd-pipeline` |
| Is a commit, branch or pull request being created or organized, or a merge conflict resolved? | `git-workflow` |
| Is a version being numbered, tagged or announced, or a public feature deprecated or removed? | `release-management` |
| Does a README, docstring, guide or architecture record need writing or updating? | `documentation` |
| Are logs, metrics, traces or alerts being added or fixed? | `observability` |
| Are backups, failover or recovery from losing a system being planned or tested? | `disaster-recovery` |

### Match
- Answer by meaning, not by keyword. A topic word alone isn't a yes: the kind of work has to fit too, such as explaining, reviewing or changing something.
- Pick the fewest skills that cover the request, the most specific first. Add another only for a separate decision or risk, including one the user didn't mention.
- Never assume what an unclear request means, even when one meaning seems obvious. Existing code shows what the app does now, not what the user wants, so ask and settle the meaning before building.
- Always load a skill the user asks for by name.
- If an installed skill outside the table fits better, use it. If a skill in the table isn't installed, go ahead without it and say so.
- Never invent a skill name. If no question gets a yes and no other installed skill fits, go ahead without a skill and say so.

### Load
- Read the full `SKILL.md` of each match before you answer or change anything, even when the task looks simple. The table only helps you choose and holds no guidance.
- Use the agent's built-in skill loading if it has one. Otherwise, read `<name>/SKILL.md` in the folder that contains this skill's folder.
- Open a skill's references only when their cue matches the task.

### Reassess
Go through the table again for every new request, and when the work changes: a cause is found, a solution adds a risk, or the user answers a question or changes the scope. Reread this file only if the table is no longer in context. Load any new match before the work it affects. Reuse a skill that is still in context, and stop applying one whose task is finished.
