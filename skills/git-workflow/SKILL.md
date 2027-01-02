---
name: git-workflow
description: "Creates and manages branches, commits, and pull requests, and resolves merge conflicts, so history stays clean and easy to review. Use when committing, when creating or opening a pull request, when resolving merge conflicts, or when the user asks how to structure branches or write commit messages."
---

# Git Workflow

## Goal
Keep version history clean, reviewable, and easy to bisect or revert.

## Why
Good history explains *why* code changed, makes reviews faster, and turns `git bisect` and `git revert` into reliable tools instead of archaeology.

## Git Techniques
- Never force-push to a shared branch, and never rewrite history someone else has pulled.
- Never commit secrets. If one is committed, rotate it, because deleting it doesn't remove it from history.
- Make each commit one logical change that builds and passes the tests, so `git bisect` keeps working. Name the change in the subject line, and explain why in the body.
- Follow the project's branch naming and merge strategy. Without one, use a short-lived branch from the up-to-date default branch. Keep each pull request to one purpose, and say in it what changed, why, and how it was tested.
- Resolve a merge conflict by finding out what each side meant to do and keeping both intents. Never take one side wholesale just to clear the markers. If the intents contradict each other, ask. Run the build and tests before committing the resolution.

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
- A conflict resolution that drops one side's change with no stated reason.
