---
name: accessibility
description: "Makes interfaces usable by everyone, including keyboard, screen reader, and low-vision users, to WCAG 2.2 AA. Use when fixing contrast, focus, or labeling issues, or when the user mentions a11y, WCAG, ARIA, screen readers, keyboard navigation, or an accessibility audit."
---

# Accessibility

## Goal
Make sure every feature can be perceived, operated, and understood with a keyboard, a screen reader, zoom, or reduced motion, meeting WCAG 2.2 AA.

## Why
Inaccessible interfaces lock out a large share of users and expose the product to legal risk. Accessibility built in from the start is cheap, while retrofitting it later means reworking markup, interactions, and design.

## Accessibility Patterns
- Before building or reviewing a custom dialog, tabs, combobox, menu, accordion, switch, tooltip or live message, read [references/widget-patterns.md](references/widget-patterns.md) for its keyboard and ARIA behavior.
- Don't judge contrast by eye. Run [scripts/contrast.py](scripts/contrast.py) from this skill's folder on each color pair, including hover, focus and dark mode: `python <skill-folder>/scripts/contrast.py <text-hex> <background-hex>`. Add `--type large` for large text, or `--type ui` for control borders, icons and focus outlines.
- Never remove the focus outline without providing a visible replacement.
- Test with a keyboard alone and with a screen reader. Automated checkers catch only part of the problems.
- Use native HTML elements (button, label, dialog) before adding ARIA. Wrong ARIA is worse than no ARIA:

```html
<!-- Inaccessible: not focusable, no role, no keyboard support -->
<div class="btn" onclick="save()">Save</div>

<!-- Accessible by default: focusable, announced, works with Enter/Space -->
<button type="button" onclick="save()">Save</button>
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Our users don't use screen readers." | You can't see who leaves. And keyboard, zoom and contrast needs are common. |
| "The automated checker passes." | Checkers find only some of the issues. Keyboard and screen reader testing finds the rest. |
| "We'll do an accessibility pass later." | Retrofitting means reworking markup and interactions. Building it in costs very little. |

## Red Flags
- Clickable `div`s or `span`s.
- `outline: none` with no replacement focus style.
- Form inputs without labels, or with placeholder text as the only label.
- Information shown only through color.
