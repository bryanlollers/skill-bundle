---
name: git-workflow
description: "Keeps version control history clean with good branching, atomic commits, clear commit messages, and reviewable pull requests. Use when committing, opening a pull request, or resolving merge conflicts, or when the user asks how to structure branches or write commit messages."
---

# Git Workflow

## Goal
Keep version history clean, reviewable, and easy to bisect or revert.

## Why
Good history explains *why* code changed, makes reviews faster, and turns `git bisect` and `git revert` into reliable tools instead of archaeology.

## Git Techniques
- Never force-push to a shared branch, and never rewrite history someone else has pulled.
- Never commit secrets. If one is committed, rotate it, because deleting it doesn't remove it from history.
- Every commit should build and pass the tests, so `git bisect` keeps working.

Commit message template:

```text
Add rate limiting to password reset endpoint

Reset requests were unlimited, allowing email flooding and token
brute-forcing. Limit to 5 requests per account per hour.

Refs: SEC-142
```

## Red Flags
- Commit messages like "fix", "wip" or "updates" on a branch ready for review.
- A single PR mixing a feature, a refactor and dependency upgrades.
- `git push --force` to `main` or a shared branch.
