---
name: component-design
description: "Designs reusable UI components with small, clear APIs that compose well and cover all their states. Use when creating or refactoring a shared component or component library, when a component has too many props or is copy-pasted with tweaks, when building forms or interactive widgets, or when the user mentions Storybook, slots, variants, or composition."
---

# Component Design

## Goal
Build components that do one job, expose a small and predictable API, compose with other components, and handle every state: loading, empty, error, disabled, and overflow.

## Why
Components are reused everywhere, so a confusing API or a missing state is a bug multiplied across the app. Well-designed components speed up every future screen, while poorly designed ones get forked and drift apart.

## Component Design Patterns
- Before adding or changing a shared component, read [references/framework-components.md](references/framework-components.md) and complete its lookup step: every framework detail the task needs gets a line in `docs/topics/ui-components.md` before you write code.
- Design for every state up front: loading, empty, error, partial data, disabled, and long or missing text.
- Keep the props API small. Prefer composition (nested content or slots) over a growing list of boolean flags.
- Let the parent own data and side effects. A presentational component that only takes props is easy to test, reuse and preview.
- Pass standard attributes (classes, `id`, `aria-*`) through to the element, and give parents a way to reach it, so consumers can style and label the component without forking it.

## Red Flags
- Component code was written while a framework detail it needs had no line in the topic file.
- Props like `isPrimary`, `isLarge`, `isCompact`, `hideIcon` piling up on one component.
- A component that fetches its own data and also handles layout and styling.
- No empty or error state, or text that overflows when it's long.
- Consumers wrapping the component in extra elements just to pass a class or label.
