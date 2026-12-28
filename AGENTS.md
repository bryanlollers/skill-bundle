# AGENTS.md

These instructions are for agents working on this repository: maintaining the skill bundle itself. They are not part of the skills.

- Don't copy this file (or `CLAUDE.md`) when installing skills. Only the folders inside `skills/` get installed.
- Never refer to this file from inside a skill. Every skill must work on its own once it's installed.
- Keep skills agent-agnostic. Don't name a specific agent, product or tool in a skill, and don't use features that only one harness supports. Write "the agent", not "Claude", and "a file-read tool", not a product-specific tool name.

## Working on skills

Before you create, edit, or review anything in `skills/`, read [`references/skill-anatomy.md`](references/skill-anatomy.md) and follow it. It defines the folder layout, the frontmatter format (including where triggers go), and the required body sections.

After changing a skill, check it against the checklist in that file.

## Open work

Planned work is in [`references/todo-list.md`](references/todo-list.md). Read it when you're asked to continue the work or pick the next task, and update it when you finish an item.
