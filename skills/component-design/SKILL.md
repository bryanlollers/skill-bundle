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
- Design for every state up front: loading, empty, error, partial data, disabled, and long or missing text.
- Keep the props API small. Prefer composition (children or slots) over a growing list of boolean flags.
- Let the parent own data and side effects. A presentational component that only takes props is easy to test, reuse and preview.
- Forward standard attributes (`className`, `id`, `aria-*`, refs) so consumers can style and label the component without forking it.
- Follow the closest existing component for props, slots, events and styling. Those conventions, and how attributes are forwarded, differ by framework and version, so check the docs only where no local example settles it.

## Red Flags
- Props like `isPrimary`, `isLarge`, `isCompact`, `hideIcon` piling up on one component.
- A component that fetches its own data and also handles layout and styling.
- No empty or error state, or text that overflows when it's long.
- Consumers wrapping the component in extra elements just to pass a class or label.
