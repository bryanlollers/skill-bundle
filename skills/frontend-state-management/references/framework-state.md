# Framework State Reference

What to look up about state for the UI framework in use, and rules that hold in any of them. Frameworks track changes in very different ways, so a pattern that's right in one can be a bug in another.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/frontend-state.md` if it exists. Use its answers for the points below if it matches the versions of the framework and any state library. A current file is enough for writing or reviewing code, so don't recheck its confirmed rules, unless one is unclear or doesn't fit what you see. For anything missing or out of date, search that version's official documentation for the framework, its router and any state library:

- **How a change is noticed:** by replacing a value, by changing it in place, or through signals. This decides whether changing an object in place updates the screen.
- **What runs again after a change:** the whole component, or only the parts that read the value.
- **Derived values:** the built-in way to compute one, and whether it's cached.
- **Side effects:** when they run, how to clean up, and what the docs say not to use them for.
- **Sharing state:** the built-in way to share it without passing it through every level, and what updates when it changes.
- **Server data:** whether the framework or router already loads and caches it, before adding a library.
- **Server rendering:** what runs on the server, and how state reaches the browser.

Save what you confirm to `docs/topics/frontend-state.md` in the project, creating it if needed (you don't have to ask first), so the next session doesn't repeat the search. Record the technology and version, the date checked, and an official docs link for each rule. List what you couldn't confirm separately, and tell the user about it.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data. If the task is read-only, such as a review, report the findings instead of writing the file.

## Lasting rules

- **Follow what the project already uses.** Don't add a second state library to fix one screen.
- **On a server, module-level state is shared between users.** Create stores for each request, or one user's data can appear for another.
- **The first browser render must match the server's HTML.** Values such as the current time, random numbers or saved browser settings differ, so apply them after the page has loaded.
- **Ignore late replies.** When the input changes before a request finishes, cancel it or drop the old answer, or stale data overwrites new data.
- **Clean up subscriptions, timers and listeners** when a component goes away.
- **Measure before adding caching to avoid updates.** It adds complexity, and some frameworks already do it.
