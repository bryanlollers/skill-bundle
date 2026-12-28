# To-Do List

Open work on this skill bundle, in priority order. Follow [`skill-anatomy.md`](skill-anatomy.md) for every item, especially its [Bundled files](skill-anatomy.md#bundled-files) rules.

When you finish an item, tick it and move it to **Done**. Add new work under the section that fits.

## Project spec and topic files

Built and tried out. The design is kept here for reference.

**Problem:** references tell the agent to look up stack details in the official docs, but nothing saves the answers, so every session repeats the search.

**Design:** the answers are saved in the user's project, not in the skill folders. Installed skills can be shared by projects with different stacks, and an update could overwrite the answers.

```
docs/
  project-spec.md            # what the project is; skills check this first
  topics/
    database-migrations.md   # looked-up details for this project's stack
    deployment.md
```

- **`project-spec.md`** is short and approved by the user. It has the purpose, stack, where each version is defined, constraints, and links to the topic files.
- **Topic files** hold the rules for this project's stack on one topic. Each records the official docs link, the version and date checked, and anything not confirmed. The agent creates one only when a task first needs it.

How skills use them:

1. Read `project-spec.md`. If it doesn't exist, draft it from the repo, ask the user about the gaps, and get approval.
2. Open the topic file for the task.
3. If it's missing, or its version no longer matches the project, search the official docs and write or update it.

Rules to include:

- Save only what the official docs confirm, never guesses. Never save secrets, internal hostnames or customer data.
- The agent can add sourced facts itself, but the user approves rules and changes to the spec.
- If the spec and the project's actual config disagree, tell the user instead of picking one.
- Current notes are enough for writing or reviewing code. Open the source again before a risky action, such as running a production migration. For platforms with no version number, recheck after a set time.

## Check that references help

Compared on 2026-12-28 with three tasks, one run each way, on one strong model:

| Task | With references | Without |
|---|---|---|
| Foreign key | Rules checked in the docs, notes saved | Nearly identical SQL, from memory |
| Webhook sender | All internal addresses refused, except an Azure one the reference didn't list | All internal addresses refused, including that one |
| Deploy pipeline | An old run can't replace a newer release, and every job has a timeout | Neither, but its rollback check was better |

Repeated the same day with a smaller model (Haiku), from the same starting files:

| Task | With references | Without |
|---|---|---|
| Foreign key | Also built the index safely and checked the docs, but didn't save notes | Safe migration, asked about the index, from memory |
| Webhook sender | Refused internal addresses, but a DNS lookup bug broke delivery to every hostname | Delivery path worked, but it connected to internal addresses through DNS and several IPv6 forms |
| Deploy pipeline | Pinned actions, set timeouts, rolled back to the stored build | None of those |

The references help a smaller model much more, so keep them. The gaps found here are fixed: test normal delivery as well as refusals, save notes without asking, and stop production deploys that have no approver.

Reran the webhook task three times on Haiku with the first version of the "test both directions" rule. All three refused every internal address, including the Azure one, but one still had the DNS lookup bug. Only one tested delivery. The other two said they couldn't without a public server, so the rule now explains how to do it locally.

Three more runs with the more specific rule: all three delivered and refused every internal address, and none had the bug. Two tested delivery. The third skipped it and said so. Two test servers were left running, so the rule now says to run the server inside the test script.

## Done

- [x] Allow optional `references/` and `scripts/` folders in `skill-anatomy.md`, split by topic and never by stack.
- [x] **database-schema-design:** `references/migrations.md`, for any database.
- [x] **ci-cd-pipeline:** `references/deploy-and-security.md`, for any platform.
- [x] **security-hardening:** references for auth and sessions, file uploads, SSRF, and security headers.
- [x] **project-spec:** new skill that creates and maintains `docs/project-spec.md` and `docs/topics/`, with templates in `references/file-formats.md`.
- [x] Make the "Look up first" sections in `database-schema-design` and `ci-cd-pipeline` check the saved files before searching, and save what they confirm.
- [x] Add the "Saved lookups" convention to `skill-anatomy.md`.
- [x] Try saved lookups on a sample project in separate sessions (2026-12-28, two PostgreSQL migration tasks). The second session first rechecked three pages the topic file already covered. After the rule changed to trust current notes when writing code, a rerun looked up only what was missing.
- [x] Try a version mismatch (2026-12-28, PostgreSQL 16 notes in a project upgraded to 18). The session noticed, checked the 18 docs, used a feature new in 18, and marked the old rules as needing a recheck.
- [x] Say what to do with old rules after a version change: recheck and replace only the ones the task needs, and keep the rest under "Not rechecked since <old version or date>". A rerun of the mismatch trial followed this.
- [x] **accessibility:** `references/widget-patterns.md`, checked against the W3C patterns guide, and `scripts/contrast.py`, checked against the WCAG 2.2 formula. The script rules in `skill-anatomy.md` worked, with one addition: write commands with `<skill-folder>`.
- [x] **containerization:** `references/image-builds.md`, saved to `docs/topics/container-images.md`. One bullet wasn't enough to hold the saved lookup rules.
- [x] **internationalization:** `scripts/check-messages.py`, for flat and nested JSON.
- [x] Try an approved `project-spec.md`, `deployment.md`, and installing without `project-spec` (2026-12-28, GitHub Actions deploy pipeline). Both sessions saved sourced notes. The one with a spec knew the repo's plan has no approval button and designed around it. The one without had to ask.
- [x] Tell the agent in `using-skills` to skip skills in the index that aren't installed.
- [x] Compare results with and without the references, on a strong and a smaller model (2026-12-28). They help the smaller model much more, so they stay.
- [x] **observability:** `references/slo-alerts.md`, with burn-rate numbers from the Google SRE Workbook, saved to `docs/topics/alerting.md`. No agent has tried it yet.
- [x] **performance-optimization:** `references/measuring.md`, for choosing a profiler and load testing tool, saved to `docs/topics/performance-testing.md`. No agent has tried it yet.
- [x] Detect frameworks in `project-spec`, and add lookup references to **frontend-state-management** (`docs/topics/frontend-state.md`), **component-design** (`docs/topics/ui-components.md`) and **writing-tests** (`docs/topics/testing.md`). Tried with two Haiku sessions on a small Vue 3.5 project: the stack was detected, the second session reused the saved rules without fetching anything, and no React habits appeared. Neither session looked up every point its task needed (two-way values, element access, test tools), so working code used patterns the Vue docs now describe as older. The first session also saved the spec as a draft before it was approved. After two wording changes, both sessions were rerun from a clean copy: the first held the spec back until it was approved, but neither looked up the missing points, and both said so. Making the lookup a step that must leave a line per point in the topic file, in **component-design** and **writing-tests** only, fixed that in a third run: both sessions looked up what was missing and reused the rest. One saved Vitest rule was too broad (exit code 1 when nothing matches is true for file names, not for `-t` names). The step is now in all eight lookup references, with an added line to save only what the page says. Tried in **database-schema-design** with two Haiku sessions on PostgreSQL 16: both looked up what was missing, the second reused the rest, and no migration made the app wait on a lock for more than 47 ms on 3 million rows. Two gaps: `CREATE INDEX CONCURRENTLY IF NOT EXISTS` reports success on a rerun after a failed build and leaves the index invalid, and adding the not-null check before the backfill makes updates to unfilled rows fail. `migrations.md` now has a rule for each, not yet tried by agents. The step in the other five hasn't been tried by agents. `frontend-state.md` was not exercised.
- [x] Label the one-stack examples in `configuration-management` and `infrastructure-as-code`, and remove React-only wording.
