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
- Never remove the focus outline without providing a visible replacement.
- Test with a keyboard alone and with a screen reader. Automated checkers catch only part of the problems.
- Check what the project's component library already handles, such as focus and keyboard behavior, by testing the rendered result. On native mobile or desktop, use the platform's accessibility API instead of HTML and ARIA.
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
