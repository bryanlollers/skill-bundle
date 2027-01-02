---
name: release-management
description: "Versions, tags, and announces releases so users know what changed and whether upgrading is safe. Use when cutting a release or tagging a version, when choosing the next version number, when deciding if a change is breaking, when deprecating or removing a public feature, or when the user asks to 'bump the version', update the changelog, or write release notes."
---

# Release Management

## Goal
Ship each release with a version number that signals its risk, a changelog that says what changed, and a clear path for anyone affected by a breaking change.

## Why
Users decide whether to upgrade from the version number and the notes. A breaking change hidden in a minor release breaks their builds and costs their trust, while missing notes force them to read the diff.

## Release Techniques
- Follow the project's versioning scheme, or semantic versioning if it has none: major for breaking changes, minor for new features, patch for fixes. When unsure if a change breaks someone, treat it as breaking.
- Keep a changelog grouped by Added, Changed, Deprecated, Removed, Fixed and Security, written for users rather than copied from commit messages.
- Deprecate before removing: warn in code and docs, name the replacement, and remove only in the next major version.
- Tag every release in version control from the exact commit that was built and tested, and never move or reuse a tag.
- Get the user's approval before pushing a release tag or publishing. Show the version, the changelog and what will be published, because a published release can't be fully taken back.

```markdown
### [2.0.0] - 2026-12-23
#### Removed
- `Client.fetchAll()`, deprecated in 1.8. Use `Client.list()` instead.
#### Fixed
- Retries no longer duplicate POST requests.
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's a tiny change, a patch bump is fine." | Size doesn't matter. Any change that breaks a caller is a major version. |
| "The commit log is the changelog." | Commit messages are written for developers. Users need to know what affects them and what to do. |
| "Nobody uses that feature, just remove it." | You rarely know every user. Deprecate first and give them a release to move. |

## Red Flags
- A removed or renamed public API in a minor or patch release.
- A release with no changelog entry, or one that only lists commit hashes.
- A feature removed without an earlier deprecation warning.
- A tag that was moved, or a release built from a different commit than its tag.
