---
name: code-simplification
description: "Simplifies existing code without changing its behavior, and strips the padding from AI-generated code. Use when working code is too long, deeply nested, duplicated, or hard to follow, when restructuring would make a feature easier to add, when tidying generated code before committing it, or when the user says 'refactor', 'simplify', 'clean this up', 'clean up this generated code', 'remove the AI slop', or 'unslop'."
---

# Code Simplification

## Goal
Make code easier to read and change, in the style of the code around it, while everything it does stays the same.

## Why
Needless nesting, duplication and padding hide the real logic and slow every later change. A simplification that quietly changes behavior is worse than the clutter, because reviewers expect nothing to have changed.

## Simplification Techniques

| Rule | What to do and why |
|---|---|
| Stay in scope | Edit only the code the user named. If they named none, use the current uncommitted changes, and if there are none, ask. Report problems elsewhere instead of editing them. |
| Match the request | Restructure when asked to refactor or simplify. For generated-code cleanup, remove only what the code doesn't need. |
| Understand before removing | Read the callers and tests, and find out why a piece exists. If you can't, keep it and say so. |
| Preserve behavior | Run the tests before editing. Before changing untested logic, add characterization tests that pass on the current code, bugs included. If tests can't run, make only changes a tool can do automatically, such as a rename, and report what is unverified. |
| Take small steps | Make one change at a time and run the tests after each. If one fails, undo the change instead of editing the test. |
| Follow the project | Use its conventions and existing helpers, not personal preference. |
| Choose clarity over brevity | Avoid dense one-liners, and don't merge separate concerns to save lines. Check that a shorter form handles edge cases the same way: `value or default` also replaces `0` and an empty string, while a null check doesn't. |
| Keep bug fixes separate | Report bugs, including swallowed errors, instead of fixing them here, because a fix changes behavior and needs its own commit. In generated code, check each library call and option against the installed version, and report invented ones too. |
| Check and report the result | Read the whole diff, and undo anything out of scope or no easier to read than before. Say what changed, which checks ran, and what is unverified. |

What to simplify, and what to leave alone:

| Look for | Do | Keep |
|---|---|---|
| Deep nesting, nested ternaries | Return early, or use plain branches | The order of checks and side effects |
| Long or mixed-purpose functions, vague names | Extract, move or rename | Public names and signatures |
| Duplicated logic | Reuse an existing helper, or extract one | Copies that only look alike and change for different reasons |
| Wrappers, interfaces and options with one use | Inline them | Those a public API, framework or test needs, or that name a real concept |
| Comments that restate code or describe the edit | Delete them | Reasons, warnings, and comments that tools read |
| Dead code, unused imports, debug output | Delete after searching for uses, including by name or configuration | Anything whose use you can't rule out. Report it. |
| Guards and fallbacks for impossible cases | Delete after checking every caller | Checks on outside input, and handling for errors that can happen |

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll fix this small bug while I'm in here." | Then reviewers can't tell which lines change behavior. Report it and keep the fix separate. |
| "There are no tests, but the change is simple." | Simple-looking changes break edge cases nobody mentioned. Record the behavior first. |
| "Fewer lines means simpler." | Dense one-liners are harder to read and debug. |
| "It's easier to rewrite from scratch." | Rewrites lose the edge cases the old code handled. Work in small steps. |

## Red Flags
- Existing test expectations changed along with the code.
- A removed guard or abstraction with no check of who relies on it.
- Edits outside the named code or the uncommitted changes, other than the tests that record behavior.
- A bug fixed or an invented API replaced without being reported.
