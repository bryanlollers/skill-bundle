---
name: ai-code-cleanup
description: "Finds and removes the telltale patterns of AI-generated code, such as narrating comments, needless abstractions, defensive checks for impossible cases, and invented APIs, without changing behavior. Use when reviewing or tidying code written by an AI agent or assistant, before committing generated code, or when the user mentions 'AI slop', 'unslop', 'this looks AI-written', or 'clean up generated code'."
---

# AI Code Cleanup

## Goal
Make generated code read like the rest of the codebase: no more code, comments or abstraction than the task needs, every API real, and behavior unchanged.

## Why
Generated code is often plausible but padded, and sometimes wrong in quiet ways. The padding hides the real logic from reviewers, and invented calls or swallowed errors pass a quick read and then fail in production.

## Cleanup Techniques
- Check that every imported library, function and option exists in the project's installed versions. Invented APIs are the most dangerous kind of slop.
- Delete comments that restate the code, comments that describe the edit ('Updated to…', 'Fixed:'), and docstrings longer than the function. Keep only comments that explain why.
- Remove guards, try/catch blocks and fallbacks for cases that can't happen given the types or the callers. Keep real error handling.
- Inline wrappers, interfaces, factories and config options that have a single use, and replace new helpers that duplicate existing ones.
- Remove dead code, unused imports, placeholder TODOs and leftover debug output, and match the file's existing style and naming. Run the tests before and after, so the cleanup changes nothing users can see.

```python
# Before
def get_total(items: list[Item]) -> float:
    # Initialize the total to zero
    total = 0.0
    # Check if items is None to be safe
    if items is None:
        return 0.0
    # Loop through each item and add its price
    for item in items:
        total += item.price
    # Return the computed total
    return total

# After
def get_total(items: list[Item]) -> float:
    return sum(item.price for item in items)
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "More comments make it clearer." | Comments that repeat the code double what a reader has to scan, and they go stale when the code changes. |
| "The extra checks are just being safe." | Checks for impossible cases hide the real contract, and fallbacks that return defaults turn bugs into wrong data. |
| "It passes the tests, so it's fine." | Tests don't catch padding, duplicate helpers, or a call to an API that's only reached on a rare path. |

## Red Flags
- Comments that narrate each line, or describe the change instead of the code.
- A try/catch that logs the error and carries on.
- An abstraction with exactly one implementation or one caller.
- A call to a function or option that isn't in the dependency's docs or source.
