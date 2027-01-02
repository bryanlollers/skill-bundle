---
name: explain-this
description: "Explains how existing features, code, workflows, and architecture work, at the level of detail the user prefers. Use when someone wants to understand something without changing or assessing it, including security, infrastructure, and database topics, when they want a walkthrough, or when they ask 'what does this do?', 'explain this project', 'how does this work?', or 'why is it built this way?'."
---

# Explain This

## Goal
Give the user an accurate explanation of how the project actually behaves, at the level of detail they want. The facts, including the exceptions that matter, stay the same at every level.

## Why
An explanation pitched at the wrong level doesn't help, and one based on names or guesses teaches something false. People make decisions from these answers, so they need to know what the code shows and what is only likely.

## Explanation Techniques
| Rule | What to do and why |
|---|---|
| Choose the mode | Use the mode the user names or describes: `plain` or `engineering`. With no preference, use `plain` and offer `engineering` in one line after the first answer only. If they ask for both, give each its own section. |
| Keep the mode and subject | Write every follow-up answer in the chosen mode until the user picks another, even a short one. On a switch, explain the same subject again without asking what it was. |
| `plain` | Tell an adult with no technical background what happens, in order, and what it means for them. Define a technical term on first use, or leave it out. Don't quote code or column names. |
| `engineering` | Use precise terms. Trace the calls and data changes, and cite files, lines or symbols. Add short code excerpts only where they help. |
| Find the subject | Resolve "this" from the conversation, the selected code or the named feature. If several subjects are still plausible, ask one focused question instead of guessing. For a whole project, start with its purpose and main flow. |
| Check before explaining | Read the relevant source, configuration, tests and docs, and trace one real example from input to visible result. Include any exception that changes the answer in every mode, because a simpler answer must not become a wrong one. |
| Separate fact from inference | Say which parts the project shows and which are your inference, especially why something was built that way. Flag docs that disagree with code, and anything only a running system could confirm. Label made-up examples as made up. |
| Give the answer this shape | Use only the parts in the template below, in that order. Put each limit or exception in the step where it happens. If it fits no step, leave it out. In `plain`, keep file, function and table names out of everything but the source line. |
| Explain, don't audit | Describe what happens now, because a list of findings buries the explanation. Include a limit or gap only if it changes the result the user asked about. Leave out what would matter only with another setup, more load or a later change, along with missing features, test coverage, code quality and fixes. If you notice a serious bug outside the answer, mention only the worst one, in a single sentence with no fix. |
| Leave the project unchanged | Don't edit or create project files for an explanation, and don't fix what you notice. Reading is usually enough. If you must run code, use a copy outside the project, because even a test run can leave files behind. |

Answer template. For a "why" question, the steps are the reasons, each marked as documented or inferred:

```markdown
<Direct answer, in one to three sentences.>

1. <What happens first, including any exception at this point.>
2. <What happens next.>

Source: <files read>
<One sentence on a serious bug, only if you found one.>
<One-line offer of the other mode, in the first answer only.>
```
