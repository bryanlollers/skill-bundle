---
name: codebase-onboarding
description: "Builds a working understanding of an unfamiliar codebase before changing it: its structure, conventions, entry points, and how to build and test it. Use when starting work in a new or unfamiliar repository, when asked where something is implemented, when setting up a repository or learning its conventions for a first change, or when the user says 'get familiar with the project'."
---

# Codebase Onboarding

## Goal
Know enough about the codebase to make a change that fits its existing structure and conventions, and to verify that change with the project's own build and tests.

## Why
Changes made without understanding the codebase duplicate existing helpers, break conventions, and miss side effects elsewhere. A short look first is far cheaper than a rejected or reverted change.

## Onboarding Techniques
- Read the README, contributing guide and any agent instruction files first. They state the rules reviewers will enforce.
- Set the project up with its documented steps, and report any that fail or are missing. Find how it builds, tests and lints (package manifest, Makefile, CI config), and run the tests before changing anything, so you know the baseline. If tests already fail, record which ones and don't fix them unasked. If they can't run, say why and what stays unverified.
- Trace one real request or command from its entry point to the data layer to learn the architecture. Back every claim about how or where something works with a file and line.
- Search for an existing implementation before writing a new helper, and copy the patterns of nearby code.
- Use version history to see why confusing code exists before changing it.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's a small change, I don't need the context." | Small changes in the wrong place, or in the wrong style, still get rejected or break callers. |
| "I'll write my own helper, it's faster than searching." | Duplicate helpers drift apart, and reviewers will ask why the existing one wasn't used. |

## Red Flags
- A new utility that duplicates one already in the codebase.
- Code style, naming or structure that differs from the surrounding files.
- Changes made without first running the existing test suite.
- Claims about how the code works with no file or line to back them up.
