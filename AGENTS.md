# AGENTS.md

These instructions are for agents working on this repository: maintaining the skill bundle itself. They are not part of the skills.

- Don't copy this file (or `CLAUDE.md`) when installing skills. Only the folders inside `skills/` get installed.
- Never refer to this file from inside a skill. Every skill must work on its own once it's installed.
- Keep skills agent-agnostic. Don't name a specific agent, product or tool in a skill, and don't use features that only one harness supports. Write "the agent", not "Claude", and "a file-read tool", not a product-specific tool name.

## Working on skills

Before you create, edit, or review anything in `skills/`, read [`references/skill-anatomy.md`](references/skill-anatomy.md) and follow it. It defines the folder layout, the frontmatter format (including where triggers go), and the required body sections.

After changing a skill, check it against the checklist in that file.

When you're asked to test skills with agents, follow [`references/skill-testing.md`](references/skill-testing.md). It has the setup, the scenarios and how to judge a run.
