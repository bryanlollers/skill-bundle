# Reactivity and Server Rendering

For state that doesn't update, updates too often, or is created on a server before it reaches the browser.

## When the UI doesn't match the state

| Symptom | Likely cause | Look at |
|---|---|---|
| Value changes but the UI doesn't | The framework never saw the change: an object was mutated where a new one is expected, or a value was copied out of its reactive source | How this framework detects changes |
| UI shows an old value | A callback, timer or subscription kept a value from an earlier render or read | Where the value is read, and what re-creates the callback |
| Everything re-renders | A subscription to a whole store, or a selector that returns a new object each time | What is selected, and how it is compared |
| Changes trigger each other | An effect writes state that it also depends on | Whether the value can be derived instead |

## Server rendering

- Create stores and data caches for each request. A module-level instance on a server is shared between users and can leak one user's data to another.
- Render the same output on the server and on the first browser pass. Dates, random values, locale and browser storage often differ, so read browser-only values after the page becomes interactive.
- State embedded in the page is public and must be serialized safely. Leave out secrets and fields the user shouldn't see, and escape it so that data can't close the script tag.
- Pass data already fetched on the server into the client cache, so it isn't fetched again at once.

## Server data

- Include everything that changes the result in the cache key: filters, page, locale and the current user or tenant.
- After a write, invalidate or update every affected entry, including lists and counts.
- For an optimistic update, keep the previous value, restore it on failure, and stop an older response from overwriting the newer value.
- Clear cached user data at sign-out.

## Stack-specific considerations

A nearby feature that works usually answers these. Check the official documentation for the resolved version when it doesn't.

- Does the framework track reads automatically, or compare values between renders? Does it expect mutation or replacement?
- What is its own way to derive a value, and is the result cached?
- Which code runs on the server, in the browser, or in both?
- Which state and data-fetching libraries does the project already use? Follow them rather than adding another.
