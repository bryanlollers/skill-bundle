---
name: dependency-management
description: "Keeps third-party dependencies current, pinned, minimal, and safe. Use when adding, upgrading, or removing a package, even as a small step of another task, when lockfiles conflict or builds break after an update, when packages are outdated, unmaintained, or reported vulnerable, or when the user asks 'is this package safe?', 'update our dependencies', or to fix a CVE in a package."
---

# Dependency Management

## Goal
Maintain a dependency set that is reproducible through lockfiles, regularly updated in small steps, and free of unused, abandoned, or vulnerable packages.

## Why
Every dependency is code you ship but don't control. Letting them rot turns routine updates into risky big-bang migrations, while adding them carelessly bloats builds and widens the supply-chain attack surface.

## Dependency Techniques
| Rule | What to do and why |
|---|---|
| Confirm the package is the real one | Before installing, look up the exact name in the registry and follow it from the project's official docs or repository. A name from memory or generated code may not exist, or may be a lookalike registered by an attacker. |
| Check that it's worth adding | Look at its maintenance, license, size and what it pulls in, and whether a few lines of code would do instead. |
| Treat installing as running code | Install scripts run with your access. Check what they do for a new package, turn them off where the project allows, and keep secrets out of the install step. |
| Guard private names | Make sure internal package names can resolve only from the private registry, or a public package with the same name can replace them. |
| Install from the lockfile | Commit it, use the package manager it belongs to, and use the install command that fails when it's out of date. |
| Read the lockfile diff | Look for packages, sources or versions you didn't expect. |
| Resolve a lockfile conflict with the package manager | Merge the manifest by hand, start from the target branch's lockfile, and let the package manager update it. Never hand-edit it or delete it to start over. |
| Remove what isn't used | Search code, configuration, scripts and plugins for the package first, then remove it with the package manager and run the build and tests. |
| Upgrade in small steps | Take one major version at a time. Read the official release notes for every version you cross before upgrading, and check code and settings, including production overrides, for what they remove or change. Check that the project's runtime is supported. |
| Triage every vulnerability report | Check the resolved version, including indirect dependencies, and whether your code reaches the flaw. Fix those that are reachable or actively exploited first. If you can't tell, treat it as reachable. |
| Fix or record it | Upgrade to a patched version, and confirm that the lockfile resolves to it. If none exists, mitigate, replace, or record who accepted the risk and when to look again. Never silence a scanner without that record. |

If you can't reach the registry or an advisory source, say that the package or its vulnerabilities are unchecked.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The scanner is clean." | It knows only published flaws. A new malicious package has no advisory yet. |
| "It's only a dev dependency." | It still runs on developer machines and in CI, where the credentials are. |
| "The audit tool can fix it automatically." | A forced fix can cross major versions. Review it like any other upgrade. |

## Red Flags
- A lockfile missing from the repo, or regenerated wholesale in an unrelated PR.
- Several major-version upgrades in one change.
- A new dependency added for a function that's only a few lines long, or with no sign that its name and source were checked.
- A vulnerability ignored with no reason, owner or review date.
