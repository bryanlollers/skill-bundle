---
name: component-design
description: "Defines the boundaries, composition, reusable behavior, and public interfaces of UI components, including all their states. Use when creating or restructuring a shared component or component library, when a component has too many props or is copy-pasted with tweaks, when building the behavior of a form or interactive widget, or when the user asks to 'make this component reusable'."
---

# Component Design

## Goal
Build components that do one job, expose a small and predictable API, compose with other components, and handle every state: loading, empty, error, disabled, and overflow.

## Why
Components are reused everywhere, so a confusing API or a missing state is a bug multiplied across the app. Well-designed components speed up every future screen, while poorly designed ones get forked and drift apart.

## Component Design Patterns
- Design for every state up front: loading, empty, error, partial data, disabled, and long or missing text. Forms also need invalid, submitting and failed states, must keep what the user typed after an error, and must not submit twice. Where the project has a component gallery, add an entry for each state.
- Keep the props API small. Prefer composition (children or slots) over a growing list of boolean flags.
- Let the parent own data and side effects. A presentational component that only takes props is easy to test, reuse and preview.
- Forward standard attributes (`className`, `id`, `aria-*`, refs) so consumers can style and label the component without forking it.
- Follow the closest existing component for props, slots, events and styling. Those conventions, and how attributes are forwarded, differ by framework and version, so check the docs only where no local example settles it.

## Red Flags
- Props like `isPrimary`, `isLarge`, `isCompact`, `hideIcon` piling up on one component.
- A component that fetches its own data and also handles layout and styling.
- No empty or error state, or text that overflows when it's long.
- Consumers wrapping the component in extra elements just to pass a class or label.
