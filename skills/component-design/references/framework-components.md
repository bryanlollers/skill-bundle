# Framework Components Reference

What to look up about components for the UI framework in use, and rules that hold in any of them.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/ui-components.md` if it exists. Use its answers for the points below if it matches the versions of the framework and any component library. A current file is enough for writing or reviewing code, so don't recheck its confirmed rules, unless one is unclear or doesn't fit what you see.

**Before writing any component code, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open that version's official documentation for the framework and any component library, and find the way it recommends now.
3. Add one line per point to `docs/topics/ui-components.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the code when every point you picked has a line. In a read-only task, put the lines in your report instead.

Points to pick from:

- **Passing content in:** children, slots, snippets or templates, and how to pass data back to that content.
- **Passing attributes through:** whether extra attributes, classes and event listeners reach the root element automatically, and how to choose a different element.
- **Element access:** how a parent gets the underlying element, for example to focus it.
- **Two-way values:** the convention for a value the parent controls, and for one the component keeps itself.
- **Events:** how to declare and name them.
- **Types:** how to type props, events and slots, and how to extend a native element's attributes.
- **Styles:** how they're scoped, and how a parent can override them.
- **Unique IDs:** how to create ones that match between server and browser, for linking labels to inputs.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Lasting rules

- **Look at the existing components first.** Match their naming, file layout and styling, and extend one before adding a similar one.
- **Don't switch between parent-controlled and self-managed.** Choose one for each value, and document it.
- **Keep the native behavior.** A wrapped button should still accept `type` and `disabled`, and a wrapped input should still work in a form.
- **Merge classes and event handlers** from the parent with the component's own. Replacing either one breaks something without an error.
- **Renaming or removing a prop is a breaking change** for every place that uses it. Find them all first.
