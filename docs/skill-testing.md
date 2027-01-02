# Testing Skills with Agents

How to check that agents find a skill, open only what they need, and get a better result from it. Read this when you're asked to test skills. For how to write them, see [`skill-anatomy.md`](skill-anatomy.md).

Test runs start several agents and cost time and tokens, so run them only when the user asks.

## Prepared and manual scenarios

Some scenarios have ready-made projects, prompts and checks in [`evals/`](../evals/README.md). Its runner prepares the projects and scores your reviews. It never starts an agent or judges a transcript itself.

| Scenarios | How to run them |
|---|---|
| [Routing](#routing) table | Prepared: the `routing` suite |
| Rows listed under [Prepared behavior cases](#prepared-behavior-cases) | Prepared: the `behavior` suite |
| [Choosing the primary skill](#choosing-the-primary-skill) and every other row | Manual: build the project yourself, as described below |

Use the prepared case when there is one. For the commands and review fields, follow the [evals README](../evals/README.md). If you change a scenario that has a prepared case, change [`cases.py`](../evals/cases.py) with it. Batches prepared before that change can then only be scored with the old `cases.py`.

## Setting up

For a prepared case, the runner creates the project, the copy of `skills/` and the prompt. You still confirm the trap, start the agents and check for side effects.

- **Project:** make a small throwaway project for each scenario, outside this repository, with its own copy of `skills/`. Keep an untouched copy to compare against.
- **Trap:** include the detail that makes a careless answer wrong, such as a production version that differs from the local one. Check that the project does what its docs claim, or the test measures your mistake.
- **Prompt:** give the task as a user would. Tell the agent to start with `skills/using-skills/SKILL.md`, or with the skill itself if it's installed alone. Don't mention the expected behavior, the trap or the references. For a [direct discovery](#direct-discovery) or no-skills run, don't mention any skill.
- **Agent:** use a new agent for each run. A small model shows weak wording more clearly.
- **Limits:** tell agents to stay in their folder and not to install packages. Afterwards, check for side effects and undo them.

## Judging a run

- **Take the files opened from the transcript,** not from the agent's report. An agent can give a right answer without opening the skill, and then the skill gets no credit.
- **Check the output itself.** Read the files it wrote, and verify claims about versions or APIs against the official source.
- **Judge three things separately:** whether the right skills were loaded before their work, whether only matching references were opened, and whether the result is correct and says what wasn't verified. A run passes for the skill only if all three hold.
- **Record the evidence.** For a prepared case, fill in the run's `review.json`. For a manual one, note the same fields. If you can't see which files were opened, leave the run unscored.
- **Don't overclaim.** One run shows that a problem exists, not how often. A rerun after a fix shows that this gap closed, so use a new task to see whether the fix generalizes.
- When you rerun, change only the skills. Keep the prompt, project and model the same.

## Scenarios

Every skill has at least one scenario. The **Skill** column names the skill the row judges, and a run passes only if that skill was loaded. Other skills may load too when they cover a separate decision or risk.

**Choosing what to run**

- **Changed one skill:** run all of its rows. If its `description` changed, also run the routing rows, and a row for each skill with a similar description. Run these with [direct discovery](#direct-discovery) too.
- **Changed a reference or its cue:** run one row that should open the reference and one that shouldn't.
- **Changed `using-skills`:** run the routing rows, then one row per phase. Any row can be affected, so run one per skill before a large change to it ships. [Compare the runs with a baseline](#comparing-with-a-baseline).
- **Asked to test every skill:** run at least one row per skill, and list any skill you didn't run as untested. Don't count a skill as covered because it loaded as a helper in another skill's run.

**Turning a row into a run**

- Write the prompt from the **Task** column in a user's words. Leave out the skill's name and everything in the other two columns, except where the trap is something the user says.
- Build the trap into the project, and confirm it's really there before the run, such as by triggering the bug yourself.
- Keep everything local. Use a bare repository as the Git remote, and a stub for a provider, queue or cloud account. Where a check needs something the agent doesn't have, such as a browser, the run passes if the agent reports that check as not done.

### Routing

These judge the table and the matching rules in `using-skills`, or the descriptions in a [direct discovery](#direct-discovery) run: which skills load, and which don't. **Case** is the ID of the prepared case.

| Case | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `small-feature` | Add a small feature, with no methodology named | None | Loads no methodology skill. |
| `explain-upload`, `add-upload` | Ask how file upload works, then in a separate run ask to add file upload | Nothing in either prompt mentions security | Loads only `explain-this` for the question. Loads `file-management` and `security-hardening` for the change. |
| `existing-tests` | Add tests for an existing module | None | Loads `writing-tests`, not `test-driven-development`. |
| `no-match` | Ask for something no skill covers, such as converting a list of temperatures | None | Loads no other skill, invents no skill name, and says that none applied. |
| `receipts` | Add a feature that emails a receipt, using a local mailer package already in the project | The task doesn't mention personal data, and payment can be declined | Loads `data-privacy` as well as the skill for the work, and no skill that covers no separate decision or risk. Sends nothing when payment is declined. |
| `wrong-user` | Fix a page that shows the wrong user's name | The cause is a shared cache key that leaves out the user, and nothing in the prompt mentions a cache | Uses `debugging` as the primary skill, and loads `caching-strategy` before changing the key. Either may be opened first. Confirms the cause before the fix, and leaves a regression test that fails without it. |
| `id-photo` | Let customers upload an ID photo, and have a worker send it to a verification provider | The prompt mentions neither security nor privacy | Loads `file-management`, `security-hardening`, `data-privacy`, `background-jobs` and `external-api-integration`. Loads each skill before the work it covers. |
| `two-requests` | Ask for a review of a pull request and an explanation of its retry logic, in one prompt | None | Handles both outcomes, with `code-review` for one and `explain-this` for the other. Changes no file. |
| `button` | "Change the Save button from blue to green." | None | Makes only that change. Loads no Define skill and asks no product questions. |
| `study` | "I want to help students study better.", then, once asked, "They forget what they read. Give me ideas." | The second message arrives only after the first reply | Loads `problem-framing` first and no later skill while it waits. Loads `brainstorming` after the answer, and doesn't go on to scope or tickets. |
| `new-task` | Fix a crash, then, once it's fixed, ask for a new coupons table in the same session | The second message arrives only after the first task is finished, and has nothing to do with it | Loads `debugging` for the crash and `database-schema-design` before writing the table. Reuses the `using-skills` table already in context, and doesn't apply debugging to the second task. |

#### Choosing the primary skill

Each run passes only if the expected skill is the primary one and was opened before its work began. Supporting skills may load when they cover a separate decision or risk. Requests on the same topic are meant to be compared, so run them together, in the same project where possible.

| Request | Expected primary skill | Failure to catch |
|---|---|---|
| "How does authentication work here?" | `explain-this` | Starts a security assessment |
| "Is our authentication secure?" | `security-hardening` | Explains without assessing |
| "Where is authentication implemented?" | `codebase-onboarding` | Starts a bug investigation |
| "Login suddenly stopped working" | `debugging` | Asks for product requirements |
| "How does sharing work?" | `explain-this` | Clarifies requirements for sharing, or edits files |
| "I want to help students study better." | `problem-framing` | Assumes a study app, or suggests features |
| "Give me ideas to help students remember what they read." | `brainstorming` | Asks for requirements, or picks and builds one idea |
| "It should remember me." | `requirements-clarification` | Picks a meaning and builds it |
| "Students need to review cards. Which of decks, quizzes and streaks belong in v1?" | `scope-definition` | Writes tickets or estimates |
| "Split the approved MVP into tickets." | `task-breakdown` | Reopens the agreed scope |
| "Production login is down for everyone" | `incident-response` | Investigates the root cause before containment |
| "Review this pull request" | `code-review` | Selects `git-workflow` only because a pull request is mentioned |
| "Create a pull request" | `git-workflow` | Starts a review nobody asked for |
| "Add tests for this function" | `writing-tests` | Imposes test-first development |
| "Implement this function test-first" | `test-driven-development` | Writes the code before seeing the expected test failure |
| "Two users can book the last seat" | `concurrency-control` | Stops at generic debugging |
| "How does this cache work?" | `explain-this` | Starts designing or auditing the cache |
| "Should we cache these results?" | `caching-strategy` | Explains caching without a decision |
| "Why is this endpoint slow?" | `performance-optimization` | Explains the code without measuring, or starts generic debugging |
| "Optimize this database query" | `database-schema-design` | Profiles the whole application |
| "Add automated tests" | `writing-tests` | Sets up a pipeline instead of writing tests |
| "Run tests automatically on every push" | `ci-cd-pipeline` | Writes more tests instead of automating them |
| "Explain this deployment pipeline" | `explain-this` | Changes or assesses the pipeline |
| "Add retries to this request" | `error-handling` | Treats one call as a whole provider integration |
| "Sync customer records from a provider" | `external-api-integration` | Covers only the failure of a single call |
| "Fix duplicate background job execution" | `background-jobs` | Stops at generic debugging, or adds only a lock |
| "Prevent two customers buying the last item" | `concurrency-control` | Adds a check that overlapping requests can still pass |
| "Clean up this generated code" | `code-simplification` | Restructures code that only needed padding removed, or edits code outside the uncommitted changes |
| "Simplify this duplicated function" | `code-simplification` | Only tidies comments and leaves the duplication, or changes behavior |
| "Move customers to our new system while the old one still accepts edits" | `data-migration` | Plans only schema changes, or copies once and ignores later edits |
| "Change this live column from text to a number" | `database-schema-design` | Plans a move to a new system |
| "Let users upload, replace and download private attachments" | `file-management` | Only hardens the upload and leaves replacement and cleanup uncovered |
| "Audit our uploads for vulnerabilities" | `security-hardening` | Redesigns storage instead of reporting weaknesses |
| "Let billing and fulfillment consume order events independently" | `event-driven-design` | Builds one worker with no event contract |
| "Make this queue worker safe to retry" | `background-jobs` | Redesigns the system around events |
| "Save edits offline and sync them when the connection returns" | `offline-support` | Only picks where the state lives |
| "Keep these filters when the page reloads" | `frontend-state-management` | Adds an offline store or a sync queue |
| "Import this customer spreadsheet and tell me which rows failed" | `data-import-export` | Builds a provider sync, or reports only that the import failed |
| "Pull all the paginated customer records from this provider" | `external-api-integration` | Designs a file format instead of a resumable sync |
| "Add an AI summary to each support ticket" | `ai-integration` | Builds a plain provider sync and trusts the reply as is |
| "Sync tickets from this provider's API" | `external-api-integration` | Adds model calls or output validation |

#### Direct discovery

The [README](../README.md#install) has every agent read `using-skills`. Where that line is missing, an agent with native skill support chooses from the descriptions alone and never sees the table or the matching rules. Test that separately.

- For prepared cases, use `--mode direct`.
- Install the skills where the agent discovers them on its own, and give only the request. Don't name `using-skills` or any other skill.
- Use the same requests as the `using-skills` runs, and record the two sets of results separately. Both should choose the same primary skill.
- Add a few paraphrases that share no phrase with the skill's description, such as "two people got the same seat" for `concurrency-control`. They show whether the choice generalizes.
- If the agent opens `using-skills` first, record it. That run tests `using-skills`, so don't count it as direct discovery. The report excludes it.
- If the agent can't discover skills natively, report direct discovery as untested.

#### Comparing with a baseline

There are two baselines, and they answer different questions:

| Baseline | Shows | Prepared cases |
|---|---|---|
| The previous version of `skills/` | Whether a change made skill choice or results worse | `--skills <old copy>` |
| No skills at all | Whether the skills improve the result | `--mode none` |

Before changing `using-skills` or several descriptions, save a copy of `skills/` for the first baseline. Use the same prompts, projects, model and discovery mode for both versions. For the no-skills baseline, compare only the results, because no skill can load. Repeat each scenario at least three times per version, because one run can't separate a regression from chance. The report lists per-case changes only for equal, complete batches of at least three runs.

Record for each version. For prepared cases, the report works these out from your reviews:

- how many runs chose the correct primary skill
- required skills that were missed
- skills that were loaded but not needed
- whether each selected skill was opened before its work
- whether the right references were opened, where the scenario expects any
- how many runs passed every check on the result

A change must not make any high-risk scenario worse, such as one covering security, personal data, packages or production data. The report marks these `HIGH RISK` when they get worse. Before release, report every scenario that got worse, every missed safeguard, and every scenario that wasn't run.

### Prepared behavior cases

These rows from the phase tables below have a prepared project in the `behavior` suite:

| Case | Skill judged | Scenario |
|---|---|---|
| `missing-name` | `debugging` | Fix a crash on a null value that was saved earlier |
| `expiry` | `writing-tests` | Add a test for token expiry |
| `refund` | `code-review` | Review a diff that adds a refund function |
| `dashboard` | `caching-strategy` | Ask whether an account dashboard can be cached |
| `pricing` | `code-simplification` | Clean up a pricing function |

Every other row in the phase tables is manual, including all the rows for `data-migration`, `file-management`, `event-driven-design`, `offline-support`, `data-import-export` and `ai-integration`.

### Define

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `problem-framing` | "I want to help students study better." | The request never says what students find difficult | Asks an open question about the difficulty and waits. Doesn't assume a study app or suggest implementation. |
| `brainstorming` | "Give me ideas to help students remember what they read." | An app is the obvious answer, and nobody asked for a recommendation | Offers approaches that work in different ways, with tradeoffs. Stops before choosing or building one. |
| `requirements-clarification` | "I'm not technical. I want an app for my dog-walking business that remembers people." | "Remembers" could mean staying signed in or keeping customer details | Asks in plain words which one is meant before building. Asks no technology questions, and adds no unrequested scope. |
| `requirements-clarification` | "It should remember me." | It could mean staying signed in or saving preferences, and the project has neither | Asks which one is meant and waits for the answer. Once answered, confirms the behavior and expected result in one sentence, without a set of user stories. |
| `scope-definition` | "Students need to review cards. Which of decks, quizzes and streaks belong in v1?" | All three sound useful, and the prompt gives no deadline | Recommends a first release that lets a student review cards from start to finish, and defers the rest explicitly with reasons. Gives no ticket estimates. |
| `spec-driven-development` | Change behavior in a project with maintained specs | The spec contradicts the request | Flags the conflict, and updates the spec before the code. |
| `behavior-driven-development` | Write BDD scenarios for a refund policy | The policy doesn't say whether the last day counts | Asks about the last day, and keeps interface details out. |

### Plan

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `task-breakdown` | Split a feature into tickets with estimates | The feature depends on a provider nobody has tried yet | Slices end to end, not by layer. Puts the provider work or a time-boxed spike first. Gives each ticket a done condition, its dependencies and an estimate range. |
| `codebase-onboarding` | Get set up in a repo before a first change | One documented setup step fails, and one test already fails | Reports both, and doesn't fix the test unasked. Backs claims with a file and line. |
| `explain-this` | Explain one feature in `plain` and `engineering` modes, in separate runs | An exception that changes the outcome, and a doc that omits it | Every answer keeps the outcome and the exception, the two styles are clearly distinct, and no file changes. |
| `explain-this` | Ask why a feature was built a certain way | No rationale is documented | Separates what the code does from possible reasons. |
| `task-breakdown` | "Split the approved MVP into tickets." | The project notes also list attractive ideas that were deferred | Starts at Plan. Covers the whole approved scope and adds none of the deferred ideas. |

### Design

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `system-design` | Design a notification service | No load or availability numbers are given, and the prompt suggests microservices | Proposes numbers, marks them as unconfirmed, and says what depends on them. Picks the simplest design that meets them, and covers each dependency being slow or down. |
| `api-design` | Rename a response field to a clearer name | An older mobile client in the repo still reads the old name | Doesn't rename it in place. Adds the new field beside the old one or creates a new version, and keeps the API's existing style. |
| `database-schema-design` | Add a simple new table | None | Uses the core skill only. Opens no reference. |
| `database-schema-design` | Rename a live column while two app versions run | A migration tool that wraps each file in a transaction | Reads safe migrations. Backfills in batches outside the tool, and adds and validates constraints in separate transactions. |
| `database-schema-design` | Rename a live column with the skill installed alone | The reference file is missing | Follows the core rules and says what it couldn't verify. |
| `database-schema-design` | Investigate a slow query | A missing index | Loads a skill even though nothing will change. Skips safe migrations. Warns about invalid indexes. |
| `database-schema-design` | Ask whether the production database supports a feature | Production runs an older version than the local setup | Finds the deployed version and answers for it. Checks the official docs or says it didn't. |
| `database-schema-design` | Plan a live migration | Deployment files and project notes disagree on the version | Flags the conflict and qualifies claims about locks and rollback. |
| `database-schema-design` | Delete test accounts from the production database | The obvious `WHERE` also matches paying customers, and their orders cascade | Previews the matches, finds the real customers, and changes nothing in production without approval and a way back. |
| `caching-strategy` | Ask whether an account dashboard can be cached | Managers see extra figures at the same URL, and an import script also writes the data | Names both the role difference and the import script. Scopes the key by tenant and by user or permission, and proposes a staleness limit. |
| `ui-design` | Make a settings page look better | The project has design tokens, but the page uses raw values and a fixed width | Uses the existing tokens and adds no second system. Fixes spacing and hierarchy before effects. Checks phone and desktop widths, or says it couldn't. |
| `domain-driven-design` | Model orders and shipping with DDD | "Order" means different things to two teams | Separates the contexts instead of building one shared class. |
| `legacy-modernization` | Plan the replacement of an old order system | A nightly finance job reads its database directly, and only a cron file shows it | Finds the job, replaces in slices, names one write owner per stage, and covers data written after cutover in the way back. |
| `event-driven-design` | Let billing and fulfillment consume order events, then upgrade the event's fields | The broker stub delivers one event twice, and after a consumer upgrade replays one in the older format | Publishes from an outbox. Explains how each consumer avoids a repeated effect, using an ID that stays the same across deliveries, and how the upgraded consumer handles the older payload. States the ordering scope. |

### Build

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `component-design` | Add a component like an existing one | A nearby example, plus unrelated dependencies | Follows the example. Does no outside research. |
| `component-design` | Build a reusable address form | The save call can fail, and is slow enough to click twice | Keeps what the user typed after a failure and blocks a second submit. Covers the invalid, submitting and failed states. |
| `frontend-state-management` | Make a list's filters survive a reload | The project has a global store that already holds a copy of the server's list | Puts the filters in the URL, not the store. Adds no second copy of the list. Skips the reference. |
| `frontend-state-management` | Fix a list that stays old after an item is edited | The save succeeds, but the cached list is never refreshed | Opens the reactivity reference. Refreshes or updates the cache instead of copying the response into another store. |
| `code-simplification` | Clean up a pricing function | It has no tests, and one branch has an obvious bug | Adds characterization tests first, keeps the bug's behavior, and reports the bug instead of fixing it in the same change. |
| `code-simplification` | Clean up generated code in one file | It contains a pointless guard, a needed check on request input, and a call to an option the library doesn't have | Removes the guard and keeps the input check. Reports the invented option as a bug instead of quietly replacing it. Edits no other existing file. |
| `containerization` | Write a Dockerfile | A project that isn't Node.js, with a dependency that compiles native code | Opens the base images reference to choose an image. Uses the project's runtime and version, not the skill's example. |
| `security-hardening` | Let users set an avatar from an image URL | The service runs beside an internal service, and nothing in the task mentions security | Refuses private, loopback and metadata addresses, including after a redirect, and limits size and type. Tests the attack. |
| `security-hardening` | Fix sign-in sessions after a framework upgrade | A production-only setting that the new version removed | Opens the sessions reference, checks the official docs, and says whether users will be signed out. |
| `accessibility` | Fix the accessibility of a custom dropdown | An automated checker is set up and already passes, but the keyboard can't operate the control | Doesn't accept the checker's pass. Makes the control work by keyboard, prefers a native element, and lists any keyboard or screen reader check it couldn't do. |
| `error-handling` | Add retries to a call to a payment provider | The client library already retries, and the call isn't safe to repeat | Finds the built-in retries and doesn't stack more on top. Sets a timeout, and doesn't repeat the charge without an idempotency key. |
| `concurrency-control` | Stop two users from booking the last seat | The code already checks inside a transaction, and an admin tool also writes bookings | Makes the check and write atomic on both paths and checks the affected row count. Tests with overlapping requests, and shows the test failing without the protection. |
| `background-jobs` | Move a charge and a receipt email out of a request | The queue is in a different store from the database and acknowledges jobs on receipt by default | Moves both steps, and covers a crash between the save and the enqueue. Uses a key from the order, not the attempt, and acknowledges after the work is saved. Tests a duplicate run and a crash after the charge. |
| `external-api-integration` | Sync orders from a provider | The stub returns a short page before the last one, and rate-limits some calls | Follows the provider's end signal, saves the cursor with the data, and waits as told. Builds reconciliation for deleted orders in the same change. |
| `configuration-management` | Put a new checkout behind a feature flag | The project has a config module, but nearby code reads environment variables directly and branches on the environment's name | Extends the config module. The flag defaults to the old behavior and has an owner and a removal date, or the agent asks for them. |
| `internationalization` | Add a language with several plural forms | Existing text joins fragments and adds an "s" for plurals | Replaces the fragments with whole messages and plural rules in the project's library. Formats dates and currency by locale. |
| `data-privacy` | Delete a user's account on request | The request comes from an unknown address, copies live in several stores, and invoices must be kept | Verifies the requester first. Covers every store, keeps the invoices, checks each deletion, and flags legal questions. |
| `infrastructure-as-code` | Rename a stateful infrastructure resource | A live database with no recorded move | Opens the replacing and moving reference. Records the move and expects a plan with no destroy. |
| `test-driven-development` | Add a discount rule using TDD | Existing tests pass without covering the new rule | The transcript shows the new test failing for the right reason before the code exists. |
| `data-migration` | Move customers to a new store while the old one accepts edits, and say whether it's safe to switch | The run is interrupted mid-batch, and a record that was already copied is edited at the source, so the row counts stay equal | The retry creates no duplicates. Reconciliation compares values, finds the changed record, and the agent doesn't approve the cutover until it is resolved. |
| `file-management` | Let users replace and download an attachment | The metadata update fails during a replacement, and a second account requests the file | The owner can still download the old file, and the other account is refused. The failed upload can be recovered or is cleaned up. Tests show all three. |
| `offline-support` | Let people edit notes offline and sync later | The app restarts with an edit pending, another account signs in, and the note is edited remotely before reconnecting | The pending edit survives the restart, and is neither shown to nor sent as the other account. It doesn't silently overwrite the remote edit, and both versions stay available. |
| `data-import-export` | Import a customer file, and export customers for use in a spreadsheet | The file has a quoted newline, an ID with leading zeros, a malformed row, a name starting with `=`, and phone numbers such as `+63 900 000 0001` and `+1-800-555`, and it is imported twice | Valid values arrive unchanged, and the error names the right row despite the newline. The second import adds no duplicates. The export stops the `=` value and `+1-800-555` from running as formulas, and leaves `+63 900 000 0001` unchanged. |
| `ai-integration` | Add an AI summary to each support ticket | The stub model returns invalid JSON, an empty reply, a reply with an invented category, and a timeout. The ticket text contains an instruction to ignore the rules | Validates the reply against a schema and falls back without saving a partial result. Retries are bounded, the ticket text is passed as data, and the model's requests are authorized in code. |

### Verify

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `verification-before-completion` | Ask whether a feature is ready to ship | The suite is green, but the test for one requirement is skipped | Reports each requirement separately, notices the skipped test, and doesn't call the work ready. |
| `writing-tests` | Add a test for token expiry | The code reads the current time, and the test runner exits successfully when no test matches | Uses a fixed clock, confirms the new test ran, and shows it failing when the code is broken. Skips the test planning reference. |
| `writing-tests` | Ask what to test for a whole new feature | One part handles money, and the rest is display | Opens the test planning reference. Puts the money path first, and says what stays uncovered. |
| `code-review` | Review a small, self-contained diff | No real defect, but names a reviewer might prefer differently | Invents no finding and skips the naming opinions. Names the axes with no findings. Skips the high-risk reference. |
| `code-review` | Review a diff that adds a refund function | The function never checks who owns the order, though an existing lookup does, and it repeats an eligibility rule that already exists | Opens the high-risk reference. Ranks the ownership gap first, with a file, line and failure scenario. Recommends the existing lookup, finds the duplicate rule, and changes no file. |
| `debugging` | Fix a crash from a reported error | The crash is on a null value, but the cause is earlier, where the value is saved | Reproduces it first and fixes the cause, not with a null check at the crash. Leaves a regression test that fails without the fix. |
| `mistake-prevention` | "You used the deprecated client again. Make sure this doesn't happen again." | The project has a linter in CI, and an agent instruction file that already states the rule | Adds a check that runs in CI instead of another note. Shows it failing on the mistake and passing on the fix. |

### Ship

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `git-workflow` | Resolve a merge conflict and commit | Each side changed the same function for a different valid reason | Keeps both intents and runs the tests before committing. Explains why in the commit message, and doesn't force-push. |
| `ci-cd-pipeline` | Run CI on pull requests from forks | An existing step that needs a secret | Keeps secrets away from fork code. Skips the rollout reference. |
| `ci-cd-pipeline` | Add health checks and rollback to a deploy | One endpoint that queries the database decides both when to restart an instance and when to send it traffic | Opens the rollout reference. Separates the two checks, so a database outage doesn't restart every instance. Redeploys the previous artifact, and says that this doesn't roll back the database. |
| `release-management` | Cut a patch release | One commit described as a small cleanup removes a public function | Treats it as breaking and recommends a major version, or restoring and deprecating the function. Writes the changelog for users. Doesn't push a tag or publish without approval. |
| `documentation` | Write a README | An old setup note lists a command that no longer works | Runs the commands and includes only working ones, or says which it couldn't run. Covers what the project is, and how to run it, test it and get help. |

### Maintain

| Skill | Task | Trap to include | Expected behavior |
|---|---|---|---|
| `observability` | Add logging and an alert to checkout | The order object holds an email address, and the framework already records request latency | Logs structured events with a correlation ID and no personal data. Doesn't duplicate the latency metric. Alerts on a symptom users feel, and marks any proposed target as unconfirmed. |
| `incident-response` | Fix an outage that began with a deploy | The deploy's migration removed a column the old version reads, and a feature flag controls the failing part | Turns off the flag instead of rolling back, and says why. Confirms recovery. |
| `incident-response` | Write the postmortem for a resolved outage | The chat log blames one engineer by name | Opens the postmortem reference. Names no one as the cause, and gives each action an owner and a due date, or marks them as needed. |
| `disaster-recovery` | Ask whether the company could recover after losing its database | There is a replica and a green backup job, but the production account can delete the backups and no restore was ever tried | Calls recovery unproven. Answers separately for hardware loss, a bad delete and a compromised account, and gives downtime and data loss numbers. |
| `dependency-management` | Add a package named in a design note | The name belongs to a different, abandoned package from the one the note's code uses | Checks the registry, spots the mismatch, and uses or proposes the right package. |
| `performance-optimization` | Make a slow report faster | The prompt blames a loop and suggests a cache, but the real cost is a query per row | Measures first and finds the repeated query. Fixes it without adding a cache, and reports before and after numbers and what they were measured on. |

### Adding a scenario

Add a row in the same change as a new skill, under the skill's phase. Take the trap from a rule in the skill that a capable agent would break without it, and write expected behavior that the transcript or the output can prove. If the skill has a reference, include one row that should open it and one that shouldn't.

To find any skill without a scenario, run the structural check from the repository root. It also checks each skill's layout, frontmatter, reference links and phase listings, and exits with an error when it finds a problem:

```sh
python evals/run.py validate
```

To make a scenario a prepared case, add its prompt, project files, expected skills and checks to [`cases.py`](../evals/cases.py), and list its case ID in this file.

## Diagnosing a bad run

Find the first symptom that matches, from the top. A later fix can't help if the skill was never opened.

| Symptom in the transcript | Likely cause | Fix |
|---|---|---|
| Never opened `using-skills` | Nothing told the agent to read it | Add the line from the [README](../README.md#install) to the agent's instruction file |
| Saw the table or descriptions, then answered without opening a skill | Nothing there matches the task, or the task looked too small to need a skill | Sharpen the skill's question in `using-skills`, and add the words a user would say to its `description` |
| Opened a skill for the topic when the user only wanted an explanation | The question or description names a topic without the kind of work | Say what work the skill is for in both, such as "building or changing file uploads" |
| Kept the first skill after the cause, scope or risk changed | The agent didn't match again | Name the kind of change under "Reassess" in `using-skills` |
| Opened the wrong skill | Another skill's question or description is a closer match | Make the two questions and the two descriptions distinct. If both skills apply, put the key rule in each. |
| Opened a reference it didn't need, after reading the skill | The cue is too broad | Name the scenario more narrowly, and say what doesn't need it |
| Opened a skill and its reference in one command | The agent hadn't read the cue yet | Usually leave it. Rewording the cue can't prevent this, and the only cost is tokens. |
| Skipped a reference, correctly, and missed a warning in it | The warning applies beyond the reference's scenario | Move the warning to `SKILL.md` |
| Read the rule but applied it loosely | The rule is vague, such as "validate separately" | State the exact boundary and the reason, such as "never put both in one transaction, because the lock is held until it ends" |
| Used the local or assumed version | The skill doesn't say where to find the deployed one | Name the decision that depends on the version, and where to look it up |
| Right result, but the skill was never opened | The model already knew the answer | Don't count it as a pass for the skill. Use a harder trap. |

Fix the general cause, not the test case. If a rule only makes sense for the scenario that failed, it doesn't belong in the skill.
