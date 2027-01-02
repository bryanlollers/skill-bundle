---
name: refactoring
description: "Improves code structure without changing its behavior. Use when a function or class is too long, duplicated, or does too many things, when reshaping code would make a feature easier to add, or when the user asks to clean up, simplify, or restructure code."
---

# Refactoring

## Goal
Make code easier to read, change, and extend without changing what it does.

## Why
Code that is hard to understand slows every future change and breeds bugs. Small, safe refactors pay down that debt step by step without risking a big-bang rewrite.

## Refactoring Techniques
- Make sure tests cover the code first. Where they don't, add characterization tests that record what it does now, bugs included, before changing it.
- Never mix refactoring and behavior changes in the same commit.
- Take small steps, and run the tests after each one. If they can't be run, make only changes a tool can do automatically, and report the result as unverified.
- Use named refactorings (extract function, rename, inline, move) so each step is small and easy to review.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll fix this small bug while I'm in here." | Then the refactor changes behavior, and the reviewer can't tell which diff lines matter. Make it a separate commit. |
| "There are no tests, but the change is simple." | Simple-looking changes break callers you didn't know about. Add characterization tests first. |
| "Easier to rewrite it from scratch." | Rewrites lose the edge cases the old code handled. Refactor in steps unless you can fully specify the behavior. |

## Red Flags
- A "refactor" commit that changes test expectations.
- A large diff with no test run between steps.
- Renames and logic changes mixed in the same commit.
