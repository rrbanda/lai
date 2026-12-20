---
title: "Agent memory"
description: "Memory is text you chose to show the model later. It can be stale or wrong."
---

!!! abstract "You can explain"

    Memory is text you chose to show the model later. It can be stale or wrong.

## See it

A user says in March, "I prefer the short brief." In June the agent still starts every brief short. Nothing in the weights changed. A note was written in March and loaded in June.

Anthropic describes agent memory as knowledge the agent gained from experience and kept between sessions, as context it can read later. They also describe a separate consolidation step, which they call dreaming: an offline pass that organises notes, corrects mistakes, and decides what to load next time. The note is still text. Consolidation can preserve an error or repair one. It is not a new kind of truth.

## Three moves

1. **Write a note on purpose.** A fact worth keeping is saved outside the window, with a date. A passing remark you did not mean to store should not be in the note.
2. **Load it on purpose.** The next session sees the note only if you put it in the call. Rank, or leave it out, the way you would any other context.
3. **Correct it.** A later note has to be able to retire an earlier one. "Prefers the short brief" dated March is wrong after the user says otherwise in June. The June note wins, and the March note stops being loaded.

!!! warning "Where it breaks"

    A memory store copies a mistake forward. The model will treat a loaded note as context, including a note that is out of date.

    Consolidation can make the mistake more fluent. A cleaned-up wrong note is harder to spot than the raw one.

!!! example "Your turn"

    You have two notes. "User is on the London team," dated January. "User moved to the Berlin team," dated May.

!!! question "Check yourself"

    Which one do you load in June, and what do you do with the other?

??? success "Answers"

    Load the May note. Stop loading the January note, or mark it superseded. Loading both asks the model to pick, and it may pick the wrong one with confidence.

## Go further

- [Anthropic, The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)
- [Multi-agent patterns and their failure modes](multi-agent-patterns-and-their-failure-modes.md)
