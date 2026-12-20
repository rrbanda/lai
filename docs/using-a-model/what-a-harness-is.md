---
title: "What a harness is"
description: "The harness is everything around the model: the loop, the tools, the limits, and the record."
---

!!! abstract "You can explain"

    The harness is everything around the model: the loop, the tools, the limits, and the record.

## See it

The model writes the next action. The harness is the program that decides whether that action runs.

Anthropic's note on long-running agents describes a harness that keeps a coding agent working across many context windows. Each new session starts with no memory of the last one. Their fix was not a longer prompt alone. An initializer session sets up the environment, including a progress file and a git commit. Later sessions make a small change and leave artefacts the next session can read. They also report that compaction of the transcript was not enough.

## Three moves

1. **The loop.** Propose, run, observe, stop. The harness owns the stop rules.
2. **The limits.** Which tools exist, which arguments are legal, what the process can touch, and how long it may run. A sentence in the prompt is not one of these.
3. **The record.** A progress file, a commit, a log of tool calls. The next session, or the next person, starts from the record. The model's memory of the previous hour is gone when the window rolls.

!!! warning "Where it breaks"

    A harness that stores no record forces every session to rediscover the task. Anthropic's report is that a high-level prompt, looped across windows, was not enough to finish a large app.

    A harness that records everything and checks nothing will replay a bad step faithfully.

!!! example "Your turn"

    A coding task takes several sessions. The model only proposes the next edit.

!!! question "Check yourself"

    Name four things you would put outside the model.

??? success "Answers"

    The tool list, the permission check before an edit runs, the progress file, and the commit. The model can propose the edit. The harness decides whether it lands, and what the next session is allowed to see.

## Go further

- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [The agent loop](the-agent-loop.md)
