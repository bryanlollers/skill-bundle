# Skill Flow Examples

Sample requests and the skills an agent would be expected to load for each. They illustrate the routing rules in [`using-skills`](../skills/using-skills/SKILL.md) and aren't recorded test results. To check real behavior, see [`skill-testing.md`](skill-testing.md).

## How a flow works

```
User request
  → match its main concern to the skill descriptions, or to the using-skills index
  → load the best-fitting skill for the first phase the request needs
  → open a reference only if its cue matches the task
  → do the work, then move to the next phase the request needs
```

- **Phases** run Plan → Design → Build → Verify → Ship → Maintain. Most requests need only one or two.
- **Limit:** at most three skills per phase, the most specific first.
- **Order can change** when a skill calls for it. For example, tests come before refactoring untested code.
- **No match:** the agent goes ahead without a skill and says so.

## Single-skill requests

| Request | Skill | Why not its neighbor |
|---|---|---|
| "Where is password reset implemented?" | `codebase-onboarding` | Nothing is broken, so not `debugging`. |
| "Review this diff." | `code-review` | It asks for defects, not a verdict on completeness, so not `verification-before-completion`. |
| "Is this ready to ship?" | `verification-before-completion` | It asks for evidence against the requirements, so not `code-review`. |
| "Add a timeout to this API call." | `error-handling` | The call isn't in a queue or worker, so not `background-jobs`. |
| "Add a new table for coupons." | `database-schema-design` | No reference needed: safe migrations covers columns already in use. |
| "Build this price calculator with TDD." | `test-driven-development` | The tests have to drive the code, not only cover it, so not `writing-tests`. |
| "Prod is down!" | `incident-response` | Restoring service comes before finding the root cause with `debugging`. |
| "Sync orders from a provider." | `external-api-integration` | It covers the whole sync, not the failure of one call, so not `error-handling`. |
| "Can we cache account dashboards?" | `caching-strategy` | The cache is on the server, so not `frontend-state-management`. |
| "Can we recover after losing the primary database?" | `disaster-recovery` | Nothing is down yet, so not `incident-response`. |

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

### Build a feature from a vague request
> "Let users share files with people outside their team."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Plan | `requirements-clarification` | Settles who can share, for how long, and the acceptance criteria |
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
| 1 | Plan | `behavior-driven-development` | Agrees on examples of the policy, including the last allowed day |
| 2 | Build | `test-driven-development` | Drives the code behind each scenario from failing tests |

The user named both methodologies. Without that, `requirements-clarification` and `writing-tests` would fit instead.

### Clean up untested code
> "This function is 400 lines with no tests. Clean it up."

| Step | Phase | Skill | What it contributes |
|---|---|---|---|
| 1 | Verify | `writing-tests` | Records current behavior before anything changes |
| 2 | Build | `refactoring` | Restructures in small steps while the tests stay green |

## No matching skill

> "Rename this variable to `userCount`."

No skill fits, so the agent makes the change and says that no skill applied.

## Keeping this file current

Use only skills that exist in `skills/`. When you add, rename or remove a skill, or change its triggers, update any example it affects.
