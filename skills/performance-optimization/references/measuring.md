# Measuring Performance Reference

How to choose a profiler and a load testing tool for any stack, and how measurements mislead. Tools and their options differ by runtime and version, so look them up instead of naming one from memory.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/performance-testing.md` if it exists. Use its answers for the points below if it matches the runtime and tool versions. A hosted tool has no version, so recheck answers more than 90 days old. A current file is enough for planning or reviewing a measurement, so don't recheck its confirmed rules. Open their sources again only before profiling or load testing a live system, or when a rule is unclear or doesn't fit what you see.

**Before choosing a profiler or running a load test, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open the official documentation for the runtime, the database and the tool, and find the way it recommends now.
3. Add one line per point to `docs/topics/performance-testing.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start measuring when every point you picked has a line. In a read-only task, put the lines in your report instead.

Points to pick from:

- **What's already there:** the profiler that ships with the runtime, and any tool the project or its monitoring service already has. Prefer those to a new dependency.
- **What the profiler measures:** CPU time, elapsed time, memory allocated or memory still held.
- **Overhead:** whether it's safe to run in production, and how much it slows the code.
- **Build settings:** what it needs to show readable names, such as debug symbols or source maps, and whether a debug build changes the result.
- **Database side:** how to find the queries that take the most total time, not only the slowest single ones.
- **Load model:** whether the load tool can send requests at a fixed rate, and how it reports percentiles and dropped requests.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version or date>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Match the tool to the symptom

| Symptom | Measure |
|---|---|
| Slow, with high CPU | CPU profile |
| Slow, with low CPU | Elapsed time or a trace: it's waiting on a query, a lock, the network or a full pool |
| Memory keeps growing | Two heap snapshots taken some time apart, compared |
| Regular pauses, or high CPU in garbage collection | Allocation profile |
| Fine alone, slow under load | Load test while watching queues, connection pools and locks |

## Load testing rules

- **Get permission first.** Never load test production, a shared environment or someone else's service without the owner's agreement. Replace third parties such as payment and email with stand-ins.
- **Send requests at a fixed rate when users arrive on their own.** With a fixed number of simulated users, each waits for its reply before sending again. A slow server then gets less load, and the results look better than real life. This is called coordinated omission.
- **Check the load generator too.** If its CPU, network or connections run out, you've measured the generator.
- **Vary the data.** Requesting the same record every time measures the cache.
- **Run long enough** to get past warm-up and to reach slow problems such as leaks and full disks.
- **Agree on the target first:** the rate, the latency percentile and the error rate that count as a pass.

## Traps

- **A CPU profile doesn't show waiting.** Code blocked on a query can be missing from it completely.
- **Percentiles can't be averaged** across servers or time periods. Combine the raw data or histograms.
- **Fast errors improve latency.** Report successful and failed requests separately.
- **One run proves little.** Repeat before and after under the same conditions, and compare the difference with the normal spread between runs.
- **Change one thing at a time,** or you won't know what helped.
- **Small benchmarks can measure nothing.** The compiler may remove code whose result isn't used.
- **Profiles and heap snapshots can contain secrets and personal data.** Don't commit them or attach them to public tickets.
