---
name: ci-cd-pipeline
description: "Sets up and improves automated build, test, and deployment pipelines. Use when a project has no automated tests or deploys, when builds are slow, flaky, or differ between machines, or when the user mentions GitHub Actions, GitLab CI, Jenkins, deployments, or release automation."
---

# CI/CD Pipeline

## Goal
Automate build, test, and deploy so every change is checked and can ship safely and repeatably.

## Why
Manual builds and deploys are slow and error-prone. A reliable pipeline gives fast feedback, enforces quality gates, and makes releases routine instead of risky.

## Pipeline Techniques
- Before writing or reviewing a pipeline, read [references/deploy-and-security.md](references/deploy-and-security.md), and complete its lookup step: every detail the task needs gets a line in `docs/topics/deployment.md` before you write the pipeline.
- Build the artifact once and promote the same artifact through every environment. Rebuilding per environment means production runs something that was never tested.
- Pin tool and action versions, and cache dependencies by lockfile hash, so builds are fast and identical on every run.
- Treat a flaky test as a failed build: fix it or quarantine it with a ticket. Retrying until green hides real bugs.
- Make every deploy reversible: tag releases with a version, keep the previous artifact, and roll out in stages (canary or percentage) with an automatic rollback on failing health checks.
- Keep secrets in the CI secret store, scoped to the jobs that need them. Never echo them or pass them to builds from forks.

```yaml
# Example for GitHub Actions. Fill in each <placeholder> from the official docs.
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-<version>
    steps:
      - uses: actions/checkout@<commit-sha>
      - uses: actions/setup-node@<commit-sha>
        with: { node-version-file: .nvmrc, cache: npm }
      - run: npm ci
      - run: npm test
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Just re-run it, that test is flaky." | Every re-run teaches the team to ignore red builds, and real failures get re-run away too. |
| "We'll deploy manually for now." | Manual steps get skipped under pressure, and nobody can reproduce exactly what shipped. |
| "Rollback is rare, we don't need to automate it." | Rollback is needed during an outage, the worst time to work out the steps by hand. |

## Red Flags
- A pipeline was written while a platform detail it needs had no line in the topic file.
- A deploy job that rebuilds from source instead of using the tested artifact.
- Automatic retries on test steps, or tests marked as allowed to fail.
- Unpinned versions such as `@main` or `latest` for actions, images or tools.
- No way to deploy the previous version with one command.
