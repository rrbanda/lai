---
title: "Long-horizon agents"
description: "A long job is many steps with drift, and the drift is the design problem."
---

!!! abstract "You can explain"

    A long job is many steps with drift, and the drift is the design problem.

## See it

A job that takes a day is not one context window. It is many sessions. Each session starts blank. Anthropic's harness note says this directly: compaction of the transcript was not enough, and a high-level prompt looped across windows fell short of a large build.

Drift is the session that is no longer doing the spec. It has wandered into a neighbouring task, or it has declared victory because the progress file was cheerful. The design problem is how the next session finds out.

## Three moves

1. **A spec that survives the window.** The assignment is a file, not a paragraph at the start of a dead transcript.
2. **A small step and a check.** One change, then the test. A session that does twelve things leaves a tree nobody can attribute.
3. **A handoff that can say "not done."** The progress file records the failing test. A summary that says "almost" is how drift gets inherited.

!!! warning "Where it breaks"

    More hours make drift more likely, not less, if nothing outside the model is checking the spec.

    A long run with no durable record restarts from a guess. That guess is a new project that thinks it is the old one.

!!! example "Your turn"

    Session 6 reports the feature done. The spec's test has not been run since session 2.

!!! question "Check yourself"

    What is the status, and what does session 7 read first?

??? success "Answers"

    Unknown, and possibly drifted. Session 7 reads the spec and runs the test before it edits anything. The report from session 6 is a claim, not the status.

## Go further

- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [How to write a dated view of the field](how-to-write-a-dated-view-of-the-field.md)
