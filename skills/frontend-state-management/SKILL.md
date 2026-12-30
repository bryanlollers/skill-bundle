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
- Keep state as close as possible to where it's used, and lift it only when siblings need it. Put state that should survive a reload or be shareable (filters, tabs, page) in the URL.
- Treat server data as a cache, not app state. Use a data-fetching library that handles caching, refetching and invalidation instead of copying responses into a global store.
- Derive values during render, or with the framework's computed values, instead of storing them. Stored copies of derived data go stale.
- With server rendering, create stores and caches per request. A shared one can leak one user's data to another.
- Subscribe components to the smallest slice they need, so an update re-renders only what changed. How changes are detected depends on the framework and version, so follow the project's working stores, and check the official docs if they don't settle it.
- For UI that doesn't match its state, server rendering, or cache updates after a write, see [Reactivity and server rendering](references/reactivity-and-server-rendering.md).

## Red Flags
- The same data stored in two places, kept in sync by hand.
- An effect whose only job is to set state from other state or props.
- API responses copied into a global store with no refetch or invalidation.
- Typing in one field re-renders large unrelated parts of the page.
