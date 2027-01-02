# Skill Flow Examples

Sample requests and the skills an agent would be expected to load for each. They illustrate choosing skills through the table in [`using-skills`](../skills/using-skills/SKILL.md), or from the descriptions when an agent discovers skills natively without it, and aren't recorded test results. To check real behavior, see [`skill-testing.md`](skill-testing.md).

## How a flow works

```
User request
  → answer the questions in the using-skills table
  → pick the fewest skills that cover the request
  → add a skill only for a separate decision or risk
  → load the chosen skills before the work they cover
  → open a reference only if its cue matches the task
  → do the work, and match again when a cause, risk or scope changes
```

- **Phases** run Define → Plan → Design → Build → Verify → Ship → Maintain. They organize these examples, and most requests need only one or two.
- **No fixed limit:** the agent loads the fewest skills that cover the request, the most specific first.
- **Order can change** when a skill calls for it. For example, tests come before refactoring untested code.
- **No match:** the agent goes ahead without a skill and says so.

## Single-skill requests

| Request | Skill | Why not its neighbor |
|---|---|---|
| "Where is password reset implemented?" | `codebase-onboarding` | Nothing is broken, so not `debugging`. |
| "Explain this project." | `explain-this` | The user wants to understand it, not get ready to change it, so not `codebase-onboarding`. |
| "How does file upload work here?" | `explain-this` | The user wants to understand it, not build or assess it, so not `security-hardening`. |
| "How does authentication work here?" | `explain-this` | A security topic alone doesn't ask for an assessment, so not `security-hardening`. |
| "Is our authentication secure?" | `security-hardening` | It asks for a judgment, so not `explain-this`. |
| "Where is authentication implemented?" | `codebase-onboarding` | It asks for a location, so not `explain-this` or `debugging`. |
| "Login suddenly stopped working." | `debugging` | The cause is unknown but the outcome is clear, so not `requirements-clarification`. |
| "I want to help new volunteers settle in." | `problem-framing` | Nobody has said what is difficult for them, so not `brainstorming`. |
| "Give me ideas to get volunteers to their first shift." | `brainstorming` | The difficulty is known and the user wants options, so not `problem-framing`. |
| "It should remember me." | `requirements-clarification` | The capability is named but has two meanings, so not `problem-framing`. |
| "Which of these five features belong in v1?" | `scope-definition` | It asks what to include, not how to divide it, so not `task-breakdown`. |
| "Split the approved MVP into tickets." | `task-breakdown` | The scope is already agreed, so not `scope-definition`. |
| "Is our file upload safe?" | `security-hardening` | Same topic, but it asks for a judgment, so not `explain-this`. |
| "Help me set up this repo for my first change." | `codebase-onboarding` | A change is coming, so not `explain-this`. |
| "Review this diff." | `code-review` | It asks for defects, not a verdict on completeness, so not `verification-before-completion`. |
| "Review this pull request." | `code-review` | The pull request already exists and needs inspecting, so not `git-workflow`. |
| "Create a pull request." | `git-workflow` | Nobody asked for a review, so not `code-review`. |
| "Is this ready to ship?" | `verification-before-completion` | It asks for evidence against the requirements, so not `code-review`. |
| "Clean up this generated code." | `code-simplification` | It asks for edits, not a list of findings, so not `code-review`. |
| "Add a timeout to this API call." | `error-handling` | The call isn't in a queue or worker, so not `background-jobs`. |
| "Add a new table for coupons." | `database-schema-design` | No reference needed: safe migrations covers columns already in use. |
| "Why is this query slow?" | `database-schema-design` | It's about one query, so not `performance-optimization`. |
| "Add tests for this function." | `writing-tests` | The code already exists, and nobody asked for test-first work, so not `test-driven-development`. |
| "Build this price calculator with TDD." | `test-driven-development` | The tests have to drive the code, not only cover it, so not `writing-tests`. |
| "Production login is down for everyone." | `incident-response` | Restoring service comes before finding the root cause with `debugging`. |
| "Sync orders from a provider." | `external-api-integration` | It covers the whole sync, not the failure of one call, so not `error-handling`. |
| "Can we cache account dashboards?" | `caching-strategy` | The cache is on the server, so not `frontend-state-management`. |
| "Can we recover after losing the primary database?" | `disaster-recovery` | Nothing is down yet, so not `incident-response`. |
| "Move our customers to the new system while the old one still accepts edits." | `data-migration` | The records have to be proven in the destination, and no live column changes, so not `database-schema-design`. |
| "Let billing and fulfillment react to new orders independently." | `event-driven-design` | It asks for a contract between parts of the system, not one reliable worker, so not `background-jobs`. |
| "Save edits offline and sync them when the connection returns." | `offline-support` | The edits must survive and reach the server, not only live in the UI, so not `frontend-state-management`. |
| "Import this customer spreadsheet and tell me which rows failed." | `data-import-export` | The data comes from a file, not a provider's API, so not `external-api-integration`. |
| "Add an AI summary to each ticket." | `ai-integration` | The risk is unchecked model output, not a provider sync, so not `external-api-integration`. |

## Multi-skill requests

### Fix a bug
> "Checkout shows the wrong total when I apply a coupon."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Verify | `debugging` | Reproduces the bug and finds the root cause |
| 2 | Verify | `writing-tests` | Adds a regression test that fails without the fix |

### Stop double booking
> "Two users can reserve the last seat. Fix it."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Build | `concurrency-control` | Makes the check and the write one atomic step |
| 2 | Verify | `writing-tests` | Adds a test whose requests truly overlap |

The cause is already clear, so `debugging` isn't needed.

### Move work to a queue
> "Invoicing makes checkout slow. Move it to a worker."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Build | `background-jobs` | Handles duplicate delivery, crashes, retry limits and replay |
| 2 | Verify | `writing-tests` | Runs the same job twice, and fails it between the charge and the save |
| 3 | Maintain | `observability` | Alerts on failed jobs, if the project has nothing for that yet |

The user has already chosen the solution, so `performance-optimization` isn't needed. It would come first if the request were only "checkout is slow".

### Rename a live column
> "Rename `users.name` to `full_name` without downtime."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Design | `database-schema-design`, with its safe migrations reference | Plans the change so old and new code can both run |
| 2 | Ship | `ci-cd-pipeline` | Orders the deploys, only if the pipeline has to change |

The reference is opened here because the column is already in use.

### Go from a broad problem to a plan
> "I want to help our volunteers be more reliable."

Each row is a separate turn. The agent loads only the skill for that turn, then matches again when the user replies.

| Turn | The user says | Phase | Skill | What it contributes |
|---|---|---|---|---|
| 1 | The request above | Define | `problem-framing` | Asks what goes wrong today, and waits |
| 2 | "They forget shifts they signed up for weeks ago. What could we do?" | Define | `brainstorming` | Compares different approaches, and leaves the choice open |
| 3 | "Reminders. I also listed calendar sync, swaps and badges. What belongs in v1?" | Define | `scope-definition` | Recommends a first release, and says what is deferred and why |
| 4 | "Agreed. Break that into tickets." | Plan | `task-breakdown` | Splits the agreed scope without changing it |

The answers choose the path. If the reply in turn 2 were "They need to be able to swap shifts, but we can't agree whether a manager must approve", the next skill would be `requirements-clarification`. If the user stopped after turn 2, the ideas would be the finished result.

### Build a feature from a vague request
> "Let users share files with people outside their team."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Define | `requirements-clarification` | Settles who can share, for how long, and the acceptance criteria |
| 2 | Plan | `task-breakdown` | Splits the feature into tasks that can ship separately |
| 3 | Design | `api-design`, `database-schema-design` | Defines the endpoints, and stores links with expiry and revocation |
| 4 | Build | `security-hardening` | Checks access on every request and protects the links |
| 5 | Verify | `writing-tests`, `code-review` | Covers expired and revoked links, then looks for defects |
| 6 | Verify | `verification-before-completion` | Matches each criterion from step 1 to current evidence |
| 7 | Ship | `git-workflow` | Prepares a pull request that's easy to review |

### Build from agreed examples
> "Let's do the refund policy with BDD, then TDD the code."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Define | `behavior-driven-development` | Agrees on examples of the policy, including the last allowed day |
| 2 | Build | `test-driven-development` | Drives the code behind each scenario from failing tests |

The user named both methodologies. Without that, `requirements-clarification` and `writing-tests` would fit instead.

### Replace a legacy system
> "Replace our old billing system."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Plan | `codebase-onboarding` | Maps the old system's structure and entry points |
| 2 | Design | `legacy-modernization` | Finds who depends on it, picks the slices, and plans each cutover and way back |
| 3 | Build | `data-migration` | Moves each slice's records, and proves they match before its cutover |
| 4 | Verify | `writing-tests`, with its test planning reference | Runs the same tests against the old and new versions |

`legacy-modernization` decides what moves and when, and `data-migration` covers moving the records. The whole system is being replaced, not restructured in place, so `code-simplification` doesn't fit.

### Ask for two outcomes at once
> "Review this pull request, and explain how the retry logic in it works."

| Outcome | Phase | Skill | What it contributes |
|---|---|---|---|
| Explanation | Plan | `explain-this` | Explains the retry logic |
| Review | Verify | `code-review` | Finds defects in the change |

Each outcome gets its own primary skill. Retries are only the topic of the explanation, so `error-handling` isn't needed.

### Find a new risk partway through
> "The profile page shows the wrong name. Fix it."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Verify | `debugging` | Finds the cause: a shared cache key that leaves out the user |
| 2 | Design | `caching-strategy` | Scopes the key, and deals with entries that are already wrong |
| 3 | Verify | `writing-tests` | Adds a test with two users that fails without the fix |

The request never mentions a cache. The agent matches again once the cause is known, and loads `caching-strategy` before changing the key.

### Let users manage private files
> "Let users upload, replace and download private attachments."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Build | `file-management` | Keeps files and records in step, and keeps the old file until its replacement succeeds |
| 2 | Build | `security-hardening` | Checks the upload and download paths for ways to attack them |
| 3 | Verify | `writing-tests` | Fails a replacement halfway, and requests the file from another account |

`file-management` is the primary skill because the outcome is a working feature. For "Audit our uploads for vulnerabilities", it would be `security-hardening` alone.

### Need several skills in one phase
> "Let customers upload an ID photo, and have a worker send it to our verification provider."

The Build phase needs five skills. Each one is loaded before the part of the work it covers:

| Part | Phase | Skills | What they contribute |
|---|---|---|---|
| Upload and store the photo | Build | `file-management`, `security-hardening`, `data-privacy` | Keeps the file and its record in step, checks the file and who can read it, and sets how long it's kept |
| Send it to the provider | Build | `background-jobs`, `external-api-integration`, `data-privacy` | Handles duplicate jobs and the provider's limits, and shares only the data needed |

`data-privacy` applies to both parts, because both handle the photo. The request mentions neither security nor privacy, so the agent has to recognize those risks itself.

### Clean up untested code
> "This function is 400 lines with no tests. Clean it up."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Verify | `writing-tests` | Records current behavior before anything changes |
| 2 | Build | `code-simplification` | Restructures in small steps while the tests stay green |

## No matching skill

> "Rename this variable to `userCount`."

No skill fits, so the agent makes the change and says that no skill applied.

## Keeping this file current

Use only skills that exist in `skills/`. When you add, rename or remove a skill, or change its triggers, update any example it affects.
