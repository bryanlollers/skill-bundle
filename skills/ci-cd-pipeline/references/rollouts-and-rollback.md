# Rollouts and Rollback

For designing or changing how a tested artifact reaches production and how it is taken back.

## Choosing a rollout

| Strategy | Fits when | Watch for |
|---|---|---|
| Rolling | Old and new versions can serve traffic together | Both versions run at once, so APIs, sessions, queued messages and the database must suit both |
| Blue-green | You need a fast switch and can pay for two environments | Shared databases and queues don't switch back with the traffic |
| Canary | There is enough traffic to compare error rates | Too little traffic makes the comparison meaningless |
| Stop and replace | Only one version may run at a time | Downtime, so plan and announce it |

## Making rollback real

- Redeploy the previous artifact. Don't rebuild an old commit, because its dependencies or base image may have changed.
- Keep configuration versioned with the release, or an old version may start with settings it doesn't understand.
- Rolling back the application doesn't roll back the database. Ship schema changes separately, and keep them compatible with the previous version.
- Base the automatic trigger on what users feel, such as error rate and latency, over a window long enough to show a problem.
- Practice it. A rollback that has never run is a guess.

## Health checks

- A readiness check says the instance can take traffic. A liveness check says it should be restarted. Don't make liveness depend on a shared dependency, or one outage restarts every instance.
- Let instances finish requests in progress before they stop.
- After the deploy, run a quick check of one real user path.

## Stack-specific considerations

Take these from the project's pipeline and deployment files first, then from the platform's official documentation.

- What does the platform's rollback command restore: the artifact only, or also configuration, secrets and scaling?
- Does it stop a failed rollout by itself, or keep going?
- How long are old artifacts kept, and could cleanup delete the one you need?
- Can two deploys run at once? If so, use the CI system's concurrency control or lock.
- Which identity deploys, and can it be limited to one environment with short-lived credentials?

If the target platform or its rollback behavior can't be confirmed, say so instead of claiming that the deploy is reversible.
