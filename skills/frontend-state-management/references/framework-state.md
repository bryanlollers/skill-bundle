# Framework State Reference

What to look up about state for the UI framework in use, and rules that hold in any of them. Frameworks track changes in very different ways, so a pattern that's right in one can be a bug in another.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/frontend-state.md` if it exists. Use its answers for the points below if it matches the versions of the framework and any state library. A current file is enough for writing or reviewing code, so don't recheck its confirmed rules, unless one is unclear or doesn't fit what you see.

**Before writing any state code, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open that version's official documentation for the framework, its router and any state library, and find the way it recommends now.
3. Add one line per point to `docs/topics/frontend-state.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the code when every point you picked has a line. In a read-only task, put the lines in your report instead.

Points to pick from:

- **How a change is noticed:** by replacing a value, by changing it in place, or through signals. This decides whether changing an object in place updates the screen.
- **What runs again after a change:** the whole component, or only the parts that read the value.
- **Derived values:** the built-in way to compute one, and whether it's cached.
- **Side effects:** when they run, how to clean up, and what the docs say not to use them for.
- **Sharing state:** the built-in way to share it without passing it through every level, and what updates when it changes.
- **Server data:** whether the framework or router already loads and caches it, before adding a library.
- **Server rendering:** what runs on the server, and how state reaches the browser.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Lasting rules

- **Follow what the project already uses.** Don't add a second state library to fix one screen.
- **On a server, module-level state is shared between users.** Create stores for each request, or one user's data can appear for another.
- **The first browser render must match the server's HTML.** Values such as the current time, random numbers or saved browser settings differ, so apply them after the page has loaded.
- **Ignore late replies.** When the input changes before a request finishes, cancel it or drop the old answer, or stale data overwrites new data.
- **Clean up subscriptions, timers and listeners** when a component goes away.
- **Measure before adding caching to avoid updates.** It adds complexity, and some frameworks already do it.
