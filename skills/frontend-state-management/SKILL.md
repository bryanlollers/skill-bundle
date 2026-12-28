---
name: frontend-state-management
description: "Structures frontend components and application state so UIs stay predictable and fast. Use when choosing where state should live (local, lifted, global store, server cache), when components re-render too often or props are drilled deep, or when the user mentions Redux, Zustand, React Query, signals, or stale UI data."
---

# Frontend State Management

## Goal
Keep each piece of state in the smallest scope that needs it, separate server cache from UI state, and make data flow easy to follow and cheap to render.

## Why
Poorly placed state causes stale data, tangled components, and needless re-renders that make the UI slow and bugs hard to trace. Clear ownership of state keeps features easy to add as the app grows.

## State Management Patterns
- Before choosing or changing how state is handled, read [references/framework-state.md](references/framework-state.md), and complete its lookup step: every detail the task needs gets a line in `docs/topics/frontend-state.md` before you write code.
- Keep state as close as possible to where it's used, and lift it only when siblings need it.
- Treat server data as a cache, not app state. Use a data-fetching library that handles caching, refetching and invalidation instead of copying responses into a global store.
- Compute values from existing state instead of storing them. Stored copies of derived data go stale.
- Put state that should survive a reload or be shareable (filters, tabs, page) in the URL.
- Subscribe components to the smallest slice they need, so a change updates only what depends on it.

## Red Flags
- State code was written while a framework detail it needs had no line in the topic file.
- The same data stored in two places, kept in sync by hand.
- An effect or watcher whose only job is to set state from other state or props.
- API responses copied into a global store with no refetch or invalidation.
- Typing in one field re-renders large unrelated parts of the page.
