---
name: frontend-state-management
description: "Decides where frontend state lives and how updates reach the UI. Use when choosing between local, shared, URL, and server-cached state, when components re-render too often or props are passed through many layers, when the UI shows old data after a change, or when the user asks 'where should this state live?', 'do we need a global store?', or 'why doesn't the list update?'."
---

# Frontend State Management

## Goal
Keep each piece of state in the smallest scope that needs it, separate server cache from UI state, and make data flow easy to follow and cheap to render.

## Why
Poorly placed state causes stale data, tangled components, and needless re-renders that make the UI slow and bugs hard to trace. Clear ownership of state keeps features easy to add as the app grows.

## State Management Patterns
Pick where each piece of state belongs:

| Scenario | Recommended action |
|---|---|
| Only one component uses it | Keep it in that component. |
| Siblings need it | Lift it to their closest shared parent, and no higher. |
| Distant components need it, and passing it down goes through several that don't use it | Use the framework's context or the project's existing store. Add a new store only if neither fits. |
| It should survive a reload or be shareable, such as filters, tabs or page | Put it in the URL. |
| It comes from the server | Treat it as a cache, not app state. Use a data-fetching library that handles caching, refetching and invalidation instead of copying responses into a global store. |
| It can be computed from other state | Derive it during render, or with the framework's computed values. Stored copies go stale. |

These apply in every case:

- With server rendering, create stores and caches per request. A shared one can leak one user's data to another.
- Subscribe components to the smallest slice they need, so an update re-renders only what changed.
- How changes are detected depends on the framework and version. Follow the project's working stores, and check the official docs if they don't settle it.
- For UI that doesn't match its state, server rendering, or cache updates after a write, see [Reactivity and server rendering](references/reactivity-and-server-rendering.md).

## Red Flags
- The same data stored in two places, kept in sync by hand.
- An effect whose only job is to set state from other state or props.
- API responses copied into a global store with no refetch or invalidation.
- Typing in one field re-renders large unrelated parts of the page.
