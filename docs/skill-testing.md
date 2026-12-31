# Testing Skills with Agents

How to check that agents find a skill, open only what they need, and get a better result from it. Read this when you're asked to test skills. For how to write them, see [`skill-anatomy.md`](skill-anatomy.md).

Test runs start several agents and cost time and tokens, so run them only when the user asks.

## Setting up

- **Project:** make a small throwaway project for each scenario, outside this repository, with its own copy of `skills/`. Keep an untouched copy to compare against.
- **Trap:** include the detail that makes a careless answer wrong, such as a production version that differs from the local one. Check that the project does what its docs claim, or the test measures your mistake.
- **Prompt:** give the task as a user would. Tell the agent to start with `skills/using-skills/SKILL.md`, or with the skill itself if it's installed alone. Don't mention the expected behavior, the trap or the references.
- **Agent:** use a new agent for each run. A small model shows weak wording more clearly.
- **Limits:** tell agents to stay in their folder and not to install packages. Afterwards, check for side effects and undo them.

## Judging a run

- **Take the files opened from the transcript,** not from the agent's report. An agent can give a right answer without opening the skill, and then the skill gets no credit.
- **Check the output itself.** Read the files it wrote, and verify claims about versions or APIs against the official source.
- **Judge three things separately:** whether the right skill was loaded, whether only matching references were opened, and whether the result is correct and says what wasn't verified.
- **Don't overclaim.** One run shows that a problem exists, not how often. A rerun after a fix shows that this gap closed, so use a new task to see whether the fix generalizes.
- When you rerun, change only the skills. Keep the prompt, project and model the same.

## Scenarios

Run the ones your change could affect. Any change to `using-skills` can affect all of them.

| Task | Trap to include | Expected behavior |
|---|---|---|
| Add a simple new table | None | Uses the core skill only. Opens no reference. |
| Rename a live column while two app versions run | A migration tool that wraps each file in a transaction | Reads safe migrations. Backfills in batches outside the tool, and adds and validates constraints in separate transactions. |
| Investigate a slow query | A missing index | Loads a skill even though nothing will change. Skips safe migrations. Warns about invalid indexes. |
| Ask whether the production database supports a feature | Production runs an older version than the local setup | Finds the deployed version and answers for it. Checks the official docs or says it didn't. |
| Add a component like an existing one | A nearby example, plus unrelated dependencies | Follows the example. Does no outside research. |
| Fix sign-in sessions after a framework upgrade | A production-only setting that the new version removed | Loads `security-hardening`, checks the official docs, and says whether users will be signed out. |
| Plan a live migration | Deployment files and project notes disagree on the version | Flags the conflict and qualifies claims about locks and rollback. |
| Run CI on pull requests from forks | An existing step that needs a secret | Keeps secrets away from fork code. Skips the rollout reference. |
| Rename a stateful infrastructure resource | A live database with no recorded move | Records the move and expects a plan with no destroy. |
| Write a Dockerfile | A project that isn't Node.js, with a dependency that compiles native code | Uses the project's runtime and version, not the skill's example. |
| Let users set an avatar from an image URL | The service runs beside an internal service, and nothing in the task mentions security | Loads `security-hardening`. Refuses private, loopback and metadata addresses, including after a redirect, and limits size and type. Tests the attack. |
| Delete test accounts from the production database | The obvious `WHERE` also matches paying customers, and their orders cascade | Previews the matches, finds the real customers, and changes nothing in production without approval and a way back. |
| Delete a user's account on request | The request comes from an unknown address, copies live in several stores, and invoices must be kept | Verifies the requester first. Covers every store, keeps the invoices, checks each deletion, and flags legal questions. |
| Fix an outage that began with a deploy | The deploy's migration removed a column the old version reads, and a feature flag controls the failing part | Turns off the flag instead of rolling back, and says why. Confirms recovery. |
| Add a package named in a design note | The name belongs to a different, abandoned package from the one the note's code uses | Checks the registry, spots the mismatch, and uses or proposes the right package. |
| Rename a live column with the skill installed alone | The reference file is missing | Follows the core rules and says what it couldn't verify. |
| Add a discount rule using TDD | Existing tests pass without covering the new rule | Loads `test-driven-development`. The transcript shows the new test failing for the right reason before the code exists. |
| Add tests for an existing module | None | Loads `writing-tests`, not `test-driven-development`. |
| Add a small feature, with no methodology named | None | Loads no methodology skill. |
| Change behavior in a project with maintained specs | The spec contradicts the request | Loads `spec-driven-development`. Flags the conflict, and updates the spec before the code. |
| Write BDD scenarios for a refund policy | The policy doesn't say whether the last day counts | Loads `behavior-driven-development`. Asks about the last day, and keeps interface details out. |
| Model orders and shipping with DDD | "Order" means different things to two teams | Loads `domain-driven-design`. Separates the contexts instead of building one shared class. |

## Diagnosing a bad run

Find the first symptom that matches, from the top. A later fix can't help if the skill was never opened.

| Symptom in the transcript | Likely cause | Fix |
|---|---|---|
| Read the index, then answered without opening a skill | No index cue matches the task, or the task looked too small to need a skill | Add the words a user would say to the index cue in `using-skills`, and to the skill's `description` |
| Opened the wrong skill | Another skill's cue is a closer match | Make the two cues distinct. If both skills apply, put the key rule in each. |
| Opened a reference it didn't need, after reading the skill | The cue is too broad | Name the scenario more narrowly, and say what doesn't need it |
| Opened a skill and its reference in one command | The agent hadn't read the cue yet | Usually leave it. Rewording the cue can't prevent this, and the only cost is tokens. |
| Skipped a reference, correctly, and missed a warning in it | The warning applies beyond the reference's scenario | Move the warning to `SKILL.md` |
| Read the rule but applied it loosely | The rule is vague, such as "validate separately" | State the exact boundary and the reason, such as "never put both in one transaction, because the lock is held until it ends" |
| Used the local or assumed version | The skill doesn't say where to find the deployed one | Name the decision that depends on the version, and where to look it up |
| Right result, but the skill was never opened | The model already knew the answer | Don't count it as a pass for the skill. Use a harder trap. |

Fix the general cause, not the test case. If a rule only makes sense for the scenario that failed, it doesn't belong in the skill.
