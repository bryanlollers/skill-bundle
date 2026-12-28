---
name: project-spec
description: "Creates and maintains a project's saved spec (purpose, stack, version sources, constraints) and topic files of rules confirmed in the official docs for that stack. Use when a project has no docs/project-spec.md and stack details matter to the task, when a saved spec or topic file is missing or out of date, after a stack or version change, or when the user mentions a project spec, tech stack notes, or saving looked-up docs for later sessions."
---

# Project Spec

## Goal
Keep a short, user-approved `docs/project-spec.md` and sourced topic files in `docs/topics/`, so any session can learn the project's stack and its confirmed rules without searching again.

## Why
Stack details looked up in one session are lost in the next, so the same searches are repeated and can end in different answers. Saved notes fix that only if they can be trusted: a guess or an outdated rule in them is repeated in every later session.

## Project Spec Techniques
- Before creating or updating either kind of file, read [references/file-formats.md](references/file-formats.md) for the templates and the rules on when a saved fact is out of date.
- Draft the spec from the repo, ask the user only about what the repo can't answer, and get approval before saving it. If the user can't answer yet, put the full draft in your final message and don't create the file, not even marked as a draft. Later changes to the spec, and any rule that is a team choice, also need approval. Facts sourced from official docs don't.
- Create a topic file only when a task first needs it. Save only what the official docs confirm, with a link, and list the rest as not confirmed.
- If the spec and the project's actual config disagree, tell the user and ask which is right. Never silently pick one.
- Never save secrets, internal hostnames or customer data. These files are committed with the code.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I already know how this database behaves." | Behavior changes between versions. A rule with no source can't be checked by the next session. |
| "I'll write all the topic files now to save time." | Unused files go out of date unnoticed. Write each one when a task needs it. |
| "The topic file covers it, so I can run the migration." | Notes can be wrong or old. They're enough for writing the migration, but open the source again before running it against production. |

## Red Flags
- A rule in a topic file with no official docs link, version or date checked.
- A version number copied into the spec instead of a pointer to the file that defines it.
- The spec was created or changed without the user's approval.
- A web search for something a current topic file already answers, when nothing is about to run against production.
