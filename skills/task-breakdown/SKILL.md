---
name: task-breakdown
description: "Splits agreed features and projects into small, independently shippable tasks with dependencies and rough estimates. Use when dividing a feature, epic, or sprint into work items, when a task feels too big to start or estimate, or when the user asks to 'break this down', create tickets, estimate effort, or write an implementation plan."
---

# Task Breakdown

## Goal
Turn a large piece of work into an ordered list of small tasks, each deliverable and reviewable on its own, with dependencies and risks made visible.

## Why
Big, vague tasks hide unknowns, resist estimation, and produce huge pull requests that are hard to review. Small slices give early feedback, steady progress, and a clear picture of what is left.

## Task Breakdown Techniques
- Slice vertically: each task delivers a thin piece that works end to end (UI, API and data) rather than one layer at a time.
- Size each task to fit in one reviewable pull request, about a day of work. Split anything bigger.
- Give each task a testable done condition, and list what it depends on so the order is clear.
- Put the riskiest or most uncertain task first, or add a time-boxed spike to answer the open question.
- Estimate in ranges and say what the estimate assumes. Single numbers hide uncertainty.

## Red Flags
- Tasks named after layers or files instead of user-visible outcomes.
- A task with no clear done condition, or one estimated at more than about a day that wasn't split.
- Dependencies between tasks that aren't written down.
- The riskiest piece of work scheduled last.
