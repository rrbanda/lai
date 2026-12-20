---
title: "Choosing what stays in context"
description: "Context is a budget. You decide what is loaded, summarised, or left out."
---

!!! abstract "You can explain"

    Context is a budget. You decide what is loaded, summarised, or left out.

## See it

An agent has a system prompt, ten tool definitions, a transcript of forty turns, and a file it just read. The next call cannot take all of it once the window is full, and it can get worse before the window is full.

Anthropic's applied team describes the aim as the smallest set of high-signal tokens that still makes the desired behaviour likely. They also say "minimal" does not mean "short": the agent still needs enough to do the job.

## Three moves

1. **Load.** Put in the instruction, the one artefact the next step needs, and the tool result it must see.
2. **Summarise.** Replace a stretch of transcript with a shorter note when the exact wording is no longer the input. A summary drops details. Write down that it is a summary.
3. **Leave out.** A file the next step will not use stays on disk. The agent can read it with a tool if the step turns out to need it. That is cheaper than hoping attention finds it in a pile.

!!! warning "Where it breaks"

    A summary can drop the constraint that mattered. "The user said not to email" becomes "the user discussed email."

    Loading every tool definition up front spends the budget before the task starts. Anthropic has described tool definitions crowding the window as a practical failure of that habit.

!!! example "Your turn"

    A transcript is 30 turns. Turn 4 says not to send the mail. Turn 30 says to send the draft.

!!! question "Check yourself"

    What has to survive into the next call, in its own words?

??? success "Answers"

    The prohibition, quoted, and the current request, quoted. A summary that keeps only turn 30 will send the mail. Leaving turn 4 out is the bug.

## Go further

- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Context windows and context rot](context-windows-and-context-rot.md)
