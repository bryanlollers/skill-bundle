# Project Spec File Formats

Templates for the two kinds of file, and when to trust what they say. Both live in the user's project, never in a skill folder.

## `docs/project-spec.md`

Keep it to about one page. Leave out a section rather than fill it with guesses.

```markdown
# Project Spec
Approved by the user: <YYYY-MM-DD>

## Purpose
<What the project does and for whom, in one to three sentences.>

## Stack
| Part | Technology | Version defined in |
|---|---|---|
| Runtime | <name> | <path, such as a version file or manifest> |
| UI framework | <name, and any state or component library> | <path> |
| Backend framework | <name> | <path> |
| Test tools | <runner, and any browser testing tool> | <path> |
| Database | <name and hosting provider> | <path, or "Not in the repo: <version>, confirmed by the user on <YYYY-MM-DD>"> |
| CI platform | <name, plan, and whether the repo is public or private> | <path, or "Hosted, no version"> |

## Constraints
- <Rule the project must follow, such as a compliance or uptime requirement>

## Topics
- [Database migrations](topics/database-migrations.md)
```

- **Find frameworks in the project's direct dependencies and config files,** and confirm that the code uses them. A lockfile also lists packages that only other packages need. If there are several, as in a monorepo, list each with the folder that uses it.
- **Leave out rows that don't apply,** and add ones the project needs. Write "none" when that's useful to know, such as a server with no web framework.
- **Point to versions, don't copy them.** A copied number goes out of date at the next upgrade. The exception is a version that isn't defined anywhere in the repo.
- **Ask about production.** The version in a local compose file or CI job may not be the one production runs.
- **Record the plan or tier of hosted services.** It can't be read from the repo, and it decides which features exist, such as deploy approvals.
- **Link only topic files that exist.** Adding a link for a new topic file doesn't need approval.

## `docs/topics/<topic>.md`

Name the file after the topic, not the technology, such as `database-migrations.md` or `deployment.md`. Look for an existing file on the topic before adding one.

```markdown
# <Topic>
Applies to: <technology and version, or "<platform>, no version">
Last checked: <YYYY-MM-DD>

## Confirmed
- <Rule for this stack.> ([source](<official docs link>))

## Not rechecked since <old version or date>
- <Old rule that no task has needed since the version changed or the check expired> ([source](<official docs link>))

## Project rules
- <Team choice, approved by the user on <YYYY-MM-DD>>

## Not confirmed
- <Question the official docs didn't answer, or that couldn't be checked>
```

- **Link to the page that confirms the rule,** in the docs for the project's version when they're versioned.
- **Write the rule in your own words,** with the exact conditions the docs attach to it. Your own design choices aren't confirmed rules, so leave them out.
- **Change the date only after opening the sources again.** Reading the file isn't checking it. "Applies to" and "Last checked" describe the rules under "Confirmed".

## When a topic file is out of date

- **The version differs** from the one the project uses now.
- **The platform has no version number** and the file was last checked more than 90 days ago, or longer than the period the spec sets.
- **A source link is dead,** or behavior contradicts a rule. Only that rule is out of date, not the whole file.

When the whole file is out of date:

- Recheck only the rules the current task needs, and replace each old rule with the rechecked one. No rule should appear twice.
- Move the rest under "Not rechecked since <old version or date>", and don't rely on them until they're checked. Leave the section out when it's empty.
- Update "Applies to" and "Last checked" to match the rechecked rules.

A current file is enough for writing or reviewing code, so don't recheck its confirmed rules. Open the source again only before an action that's risky or hard to undo, such as running a production migration or changing live deploy permissions, or when a rule is unclear or doesn't fit what you see.

If the official docs can't be reached, leave the date alone, list the open points under "Not confirmed", and tell the user.
