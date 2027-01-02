---
name: ui-design
description: "Designs clean, consistent, responsive visual interfaces, covering layout, typography, color, and spacing. Use when styling or restyling a page or screen, when a UI looks cluttered, inconsistent, or breaks on mobile, when adding dark mode or design tokens, or when the user asks to 'make it look better', 'fix the layout', or 'make it responsive'."
---

# UI Design

## Goal
Produce interfaces with a clear visual hierarchy and consistent spacing, type, and color drawn from shared design tokens, laid out so they work on every screen size.

## Why
Users judge quality and trust within seconds of seeing an interface, and inconsistent visuals make products feel broken even when they work. A token-based system keeps the UI coherent as more people and features touch it, and avoids endless one-off styling fixes.

## UI Design Techniques
- Use design tokens for color, spacing, type and radius. Hardcoded values drift apart across screens.
- Use a spacing scale (such as 4 or 8 px steps) and a small type scale, so layouts line up and hierarchy is clear. Fix spacing, alignment and hierarchy before adding effects such as shadows or gradients.
- Design mobile first, and let layouts flow with flexbox, grid and relative units instead of fixed widths. Check the rendered result at phone and desktop widths, or say that you couldn't.
- Check text contrast (at least 4.5:1 for body text) and a visible focus style in both light and dark themes.
- Use the project's existing tokens, theme and styling approach before adding any. A second system drifts from the first.

Example with CSS custom properties, for a project with no tokens yet:

```css
:root {
  --space-2: 0.5rem;
  --space-4: 1rem;
  --color-text: #1a1a1a;
  --color-accent: #2557d6;
}
.card { padding: var(--space-4); color: var(--color-text); }
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's just one hex value." | One-off values multiply, and the next theme or rebrand means hunting them down one by one. |
| "It looks fine on my screen." | Users have small phones, zoom, large fonts and dark mode. Check those sizes and themes. |
| "Make it look better" means adding effects. | Most visual problems are spacing, alignment and hierarchy. Fix those before adding shadows or gradients. |

## Red Flags
- Raw hex colors or pixel values in component styles instead of tokens.
- Fixed widths that cause horizontal scrolling on narrow screens.
- Low-contrast text, or focus outlines removed with no replacement.
- Inconsistent spacing between similar elements on the same screen.
