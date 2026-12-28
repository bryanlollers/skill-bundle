# Deploy and Pipeline Security Reference

Rules that hold on any CI platform, and what to look up for the one in use. Syntax, defaults and plan limits differ and change, so don't write them from memory.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/deployment.md` if it exists. Use its answers for the points below if it matches the platform, and the installed version if it's self-hosted. A hosted platform has no version, so recheck answers more than 90 days old. A current file is enough for writing or reviewing a pipeline, so don't recheck its confirmed rules. Open their sources again only before running a production deploy or changing live permissions or secrets, or when a rule is unclear or doesn't fit what you see.

**Before writing or changing a pipeline, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open the official documentation, and find the way it recommends now.
3. Add one line per point to `docs/topics/deployment.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the pipeline work when every point you picked has a line. Current releases and SHAs are the exception: look them up each time and don't save them. In a read-only task, put the lines in your report instead.

Points to pick from:

- **Versions:** current releases of every action, plugin, component and image, and how to pin each to a commit SHA or digest. If the project already pins versions, keep them unless the task is to upgrade. Look up releases and SHAs each time instead of saving them, because the pipeline file already records the pins.
- **Untrusted changes:** what a pull or merge request from a fork can access, and which triggers give it secrets or write access.
- **Job token:** its default permissions, and how to reduce them.
- **Secrets:** how to limit them to one environment or protected branch, and what masking doesn't cover.
- **Cloud login:** how to get short-lived credentials (OIDC) instead of storing keys.
- **Approvals:** how to require one before production, whether the project's plan includes it, and what happens if it isn't set up. Some platforms create a missing environment with no protection, so make the production deploy stop when no approver is required.
- **Concurrency:** how to run one deploy at a time, and what happens to the runs that wait.
- **Artifacts:** how long they're kept, and how to use one from an earlier run.
- **Skipped and failed jobs:** what a required check reports when its job is skipped, or when a job it depends on fails.
- **Shell behavior:** whether a failure in the middle of a pipe or a multi-line script fails the job.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version or date>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Deploy and rollback

The shape is the same everywhere:

1. **Build** once from the main branch, run the tests, and store the result as an artifact or a registry image.
2. **Staging** deploys that artifact and runs a health check.
3. **Production** waits for staging and any approval, then deploys the same artifact.
4. **Rollback** redeploys an earlier artifact with the same deploy script, and never rebuilds.

- Make the deploy script fail when the health check fails, or the pipeline stays green during an outage.
- Allow only one deploy per environment at a time, and never cancel one that's running. Cancel outdated runs only for pull request checks.
- Let rollback use only artifacts from a successful run on the main branch. Otherwise, someone could deploy one built from an unreviewed change.
- Keep artifacts for longer than the oldest version you'd roll back to, and test a rollback before you need one.
- Stop an old pipeline from overwriting a newer release by accident.

## Security

- **Never run a fork's code where secrets or write access are available.** That includes its build scripts, dependencies and artifacts, not just the pipeline file.
- **Titles, branch names and commit messages are user input.** Pasting them into a script with template syntax lets an attacker run commands. Pass them as environment variables and quote them.
- **Pin third-party code to a commit SHA or digest.** Tags can be moved.
- **Give each job the least access it needs.** Only the deploy job should reach production credentials.
- **Masking isn't protection.** Anyone who can edit a job that gets a secret can print it.

## Traps

- **Caches** can be missing, outdated or written by another branch. Use them to speed up installs, never to pass build output to a deploy.
- **Path filters** can leave a required check waiting forever, or skip it without anyone noticing. Test both cases.
- **Timeouts** often default to an hour or more. Set one on every job.
- **Manual jobs** can either block the pipeline or let it pass without them, depending on settings.
