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
| Rule | What to do and why |
|---|---|
| Build the artifact once | Promote the same artifact through every environment. Rebuilding means production runs something that was never tested. |
| Make builds repeatable | Pin tool and action versions, and cache dependencies by lockfile hash. |
| Treat a flaky test as a failed build | Fix it or quarantine it with a ticket. Retrying until green hides real bugs. |
| Keep every deploy reversible | Tag releases with a version and keep the previous artifact. Confirm what a rollback restores on this platform. |
| Roll out in stages | Use a canary or percentage rollout, with an automatic rollback on failing health checks. |
| Limit who can read secrets | Keep them in the CI secret store, scoped to the jobs that need them. Never echo them. |
| Keep secrets away from fork builds | Never pass secrets to them. Which triggers expose secrets differs by CI system, so check before adding one. |

For choosing a rollout strategy, or setting up health checks or rollback, see [Rollouts and rollback](references/rollouts-and-rollback.md).

Example for GitHub Actions and Node.js. Use the project's own CI system, runtime and versions:

```yaml
jobs:
  test:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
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
- A deploy job that rebuilds from source instead of using the tested artifact.
- Automatic retries on test steps, or tests marked as allowed to fail.
- Unpinned versions such as `@main` or `latest` for actions, images or tools.
- No way to deploy the previous version with one command.
