---
name: accessibility
description: "Makes interfaces usable with a keyboard, screen reader, zoom, or reduced motion, to WCAG 2.2 AA. Use when building or fixing custom controls, when fixing contrast, focus, or labeling problems, when something can't be reached or operated by keyboard, or when the user asks for an accessibility (a11y) audit, to 'make this accessible', or to support screen readers."
---

# Accessibility

## Goal
Make sure every feature can be perceived, operated, and understood with a keyboard, a screen reader, zoom, or reduced motion, meeting WCAG 2.2 AA.

## Why
Inaccessible interfaces lock out a large share of users and expose the product to legal risk. Accessibility built in from the start is cheap, while retrofitting it later means reworking markup, interactions, and design.

## Accessibility Patterns
- Never remove the focus outline without providing a visible replacement.
- Test with a keyboard alone and with a screen reader. Automated checkers catch only part of the problems. If you can't run one of these, report that check as not done and list what a person should test.
- Check what the project's component library already handles, such as focus and keyboard behavior, by testing the rendered result. On native mobile or desktop, use the platform's accessibility API instead of HTML and ARIA.
- Use native HTML elements (button, label, dialog) before adding ARIA. Wrong ARIA is worse than no ARIA:

```html
<!-- Inaccessible: not focusable, no role, no keyboard support -->
<div class="btn" onclick="save()">Save</div>

<!-- Accessible by default: focusable, announced, works with Enter/Space -->
<button type="button" onclick="save()">Save</button>
```

- Give every input a visible label, and never convey information by color alone. Keep contrast at 4.5:1 or more for normal text, and 3:1 for large text and for the parts of controls needed to recognize them.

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
