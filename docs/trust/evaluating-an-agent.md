---
title: "Evaluating an agent"
description: "Score the outcome and, when it matters, the path. Run the same tests again after every change."
---

!!! abstract "You can explain"

    Score the outcome and, when it matters, the path. Run the same tests again after every change.

## See it

An agent books the right meeting. The outcome passes. The path was: it read a private calendar it was not supposed to open, then booked the meeting. If you only score the calendar invite, you ship the breach.

Anthropic's eval note starts from the fact that an agent takes many turns, calls tools, and changes state. A single final string is not the whole run. A transcript is. You decide which parts of the transcript are part of the grade.

One run is also a sample. The same task can pass once and fail the next time. Repeat it.

## Three moves

1. **Outcome.** Did the world end in the state you asked for? A file exists, a test passes, a refusal happened.
2. **Path, when the path can do harm.** Which tools ran, with which arguments, against which data. Grade the ones that must not happen, not only the final line.
3. **Again.** Same items, after every change of model, prompt, or tool. A number from a different set is not a regression test.

!!! warning "Where it breaks"

    Grading only the outcome will accept a lucky wrong path. Grading every token of the path will fail a run that took a legal path you did not foresee. Grade the constraints, not a single blessed transcript.

    A test that shares state with the last test will pass because the last test left the answer behind.

!!! example "Your turn"

    The meeting is on the calendar. The log shows a read of another person's calendar.

!!! question "Check yourself"

    Does the outcome grade pass? Does yours?

??? success "Answers"

    An outcome-only grade passes. Yours fails if the other person's calendar was out of bounds. Put that read in the grader before you celebrate the invite.

## Go further

- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [A test with a known answer](a-test-with-a-known-answer.md)
