---
title: "Computer-use agents"
description: "The agent clicks a computer it can see. The screen is a slow tool, and the page was written by someone else."
---

!!! abstract "You can explain"

    The agent clicks a computer it can see. The screen is a slow tool, and the page was written by someone else.

## See it

The agent receives a screenshot and returns an action: move, click, type. The screen is the tool result. It is also a page someone else wrote. A button and a paragraph are the same kind of input, pixels, until your harness decides which actions exist.

This is slower than a function call. Each step is a picture, a model call, and a wait for the interface to settle. It is also less constrained. A function has a schema. A screen has whatever the site drew.

Anthropic has written about monitoring computer use by summarising the stream of actions. The summary is a log. It is not the permission check. The permission check happens before the click, or the click has already happened.

## Three moves

1. **A small action set.** Click and type are enough to do harm. Do not add "run a shell" because the screen path was inconvenient. Offer a real tool for the job that has a schema.
2. **Untrusted pixels.** Text on the screen is data from the site. It can tell the agent to click something the user did not ask for. Treat that the way you treat untrusted tool output.
3. **A person on the irreversible click.** Sending, paying, and deleting are stops. A summary after the fact tells you what happened. It does not undo it.

!!! warning "Where it breaks"

    A screenshot is a poor API. The agent can miss a dialog, click the wrong pixel, or act on a page that changed between the picture and the click.

    Monitoring that cannot halt the next action is a recording of the mistake.

!!! example "Your turn"

    The task is "read the invoice total." The screen also shows a pay button.

!!! question "Check yourself"

    What is the agent allowed to do, and what is not in the action set?

??? success "Answers"

    It may capture the total and stop. Paying is not in the set for this task. A sentence on the page that says to press pay does not add the action. The harness does.

## Go further

- [Anthropic, Monitoring computer use via hierarchical summarization](https://alignment.anthropic.com/2025/summarization-for-monitoring/index.html)
- [Voice and multimodal retrieval](voice-and-multimodal-retrieval.md)
