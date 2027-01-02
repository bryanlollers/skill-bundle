---
name: using-skills
description: "Finds and loads the skills that apply to a software request. Use when the agent can't discover skills on its own, when deciding which skill to load, or when a task reveals new work or risks."
---

# Using Skills

## Goal
Discover the installed skills from their descriptions, load the ones that match the request, and work from their guidance.

## Why
A skill that is never loaded can't help. Some agents can't discover skills on their own, and others see every description but still start work without loading the one that matches. Checking each request against the skills' own descriptions prevents both, and the descriptions always match the skills that are installed.

## How to discover skills

### List
If the skills' names and descriptions are already in context, skip this step. Otherwise, list them once, and again only if the list is no longer in context. Run one of these from the folder that contains this skill's folder:

```sh
grep -H -m1 '^description:' */SKILL.md
```

```powershell
Select-String -Path */SKILL.md -Pattern '^description:' -List | ForEach-Object { "$($_.Path): $($_.Line)" }
```

- The folder name in each path is the skill's name.
- If a description is cut off or a skill is missing from the output, read the frontmatter of that `SKILL.md`.
- Without a shell, find each `SKILL.md` with a file-search tool and read only its frontmatter.
- Don't read the bodies yet.

### Match
- Compare the request with each description by meaning, not by keyword. A topic word alone isn't a match: the kind of work has to fit too, such as explaining, reviewing or changing something.
- Pick the fewest skills that cover the request, the most specific first. Add another only for a separate decision or risk, including one the user didn't mention.
- Never assume what an unclear request means, even when one meaning seems obvious. Existing code shows what the app does now, not what the user wants, so ask.
- Always load a skill the user asks for by name.
- Never invent a skill name. If nothing matches, go ahead without a skill and say so.

This table isn't a list of the installed skills. List the descriptions first, and use it only to choose where to start when a request is unclear or could mean different things. Start with the skill for the first question you can answer yes.

| Question | Skill |
|---|---|
| Is something failing in production right now? | `incident-response` |
| Is something broken or giving a wrong result, with no known cause? | `debugging` |
| Does the user want to understand something, without changing or assessing it? | `explain-this` |
| Is there only a broad goal, with no specific feature or problem named? | `problem-framing` |
| Could a key phrase mean different things that would lead to different results? | `requirements-clarification`, and settle the meaning before building |
| Is the goal clear, but the user wants ideas for reaching it? | `brainstorming` |
| Are the features known, but not which ones to build first? | `scope-definition` |

### Load
- Read the full `SKILL.md` of each match before you answer or change anything, even when the task looks simple. A description only helps you choose and holds no guidance.
- Use the agent's built-in skill loading if it has one. Otherwise, read `<name>/SKILL.md` in the folder next to this skill.
- Open a skill's references only when their cue matches the task.

### Reassess
Match again for every new request, and when the work changes: a cause is found, a solution adds a risk, or the user answers a question or changes the scope. Use the list already in context, and load any new match before the work it affects. Reuse a skill that is still in context, and stop applying one whose task is finished.
