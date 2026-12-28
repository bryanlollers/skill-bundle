# Framework Components Reference

What to look up about components for the UI framework in use, and rules that hold in any of them.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/ui-components.md` if it exists. Use its answers for the points below if it matches the versions of the framework and any component library. A current file is enough for writing or reviewing code, so don't recheck its confirmed rules, unless one is unclear or doesn't fit what you see. For anything missing or out of date, search that version's official documentation for the framework and any component library:

- **Passing content in:** children, slots, snippets or templates, and how to pass data back to that content.
- **Passing attributes through:** whether extra attributes, classes and event listeners reach the root element automatically, and how to choose a different element.
- **Element access:** how a parent gets the underlying element, for example to focus it.
- **Two-way values:** the convention for a value the parent controls, and for one the component keeps itself.
- **Events:** how to declare and name them.
- **Types:** how to type props, events and slots, and how to extend a native element's attributes.
- **Styles:** how they're scoped, and how a parent can override them.
- **Unique IDs:** how to create ones that match between server and browser, for linking labels to inputs.

Save what you confirm to `docs/topics/ui-components.md` in the project, creating it if needed (you don't have to ask first), so the next session doesn't repeat the search. Record the technology and version, the date checked, and an official docs link for each rule. List what you couldn't confirm separately, and tell the user about it.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data. If the task is read-only, such as a review, report the findings instead of writing the file.

## Lasting rules

- **Look at the existing components first.** Match their naming, file layout and styling, and extend one before adding a similar one.
- **Don't switch between parent-controlled and self-managed.** Choose one for each value, and document it.
- **Keep the native behavior.** A wrapped button should still accept `type` and `disabled`, and a wrapped input should still work in a form.
- **Merge classes and event handlers** from the parent with the component's own. Replacing either one breaks something without an error.
- **Renaming or removing a prop is a breaking change** for every place that uses it. Find them all first.
