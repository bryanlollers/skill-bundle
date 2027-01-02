---
name: internationalization
description: "Prepares interfaces and content for multiple languages, regions, and writing directions. Use when adding a language or locale, when writing UI text that will be translated, when dates, numbers, currencies, or plurals come out wrong for a region, or when the user asks to 'translate the app', 'support right-to-left', or set up i18n."
---

# Internationalization

## Goal
Make every user-facing string, date, number and layout work correctly in any supported language and region without code changes.

## Why
Hardcoded strings and formats make adding a language a rewrite. Concatenated text and fixed layouts produce broken grammar, cut-off labels, and wrong dates or prices for users outside the default locale.

## Internationalization Techniques
- Put every user-facing string in message files with stable keys. Never hardcode text in code.
- Use whole messages with placeholders and plural rules, never concatenated fragments. Word order and plurals differ by language.
- Follow the project's i18n library for key names, message syntax and plural rules, which differ between libraries. Check that missing translations fall back visibly in development.
- Format dates, numbers and currencies with the platform's locale APIs, and store times in UTC.
- Leave room for text up to about 40% longer, and use logical CSS properties (`margin-inline-start`) so right-to-left layouts work.

Example with ICU message syntax:

```js
// Wrong: "You have " + n + " messages"
t('inbox.count', { count: n })
// en: "{count, plural, one {# message} other {# messages}}"
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "We only support English for now." | Pulling strings out later means touching every screen. Doing it from the start costs almost nothing. |
| "Just add an 's' for plurals." | Many languages have several plural forms, and some have none. Use plural rules. |

## Red Flags
- User-facing strings written directly in components or templates.
- Sentences built by joining translated fragments.
- Dates or numbers formatted by hand, or times stored in local time.
- Fixed-width buttons or labels, or `left`/`right` CSS that breaks in right-to-left languages.
