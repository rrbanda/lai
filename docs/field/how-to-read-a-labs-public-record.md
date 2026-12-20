---
title: "How to read a lab’s public record"
description: "Read the papers and the release notes, and keep a list of what was actually claimed."
---

!!! abstract "You can explain"

    Read the papers and the release notes, and keep a list of what was actually claimed.

## See it

A headline says a model is state of the art. The system card, if there is one, names the evals, the date, and the limits. The paper names the setup. The release note names what shipped. Those three can disagree. Your list is the disagreement, written down.

For each claim you care about, write one line: the sentence, the source, the date, the eval or the setup, and what the source did not claim. A sentence with no source does not go on the list.

## Three moves

1. **Prefer the primary page.** The paper, the system card, or the lab's own note. A recap is a lead, not an entry.
2. **Copy the scope.** "On this eval, this date, this snapshot." Drop any adjective that was not in the source.
3. **Write the non-claim.** What they did not measure, or explicitly left open. The faithfulness papers do this. A note that only records the win is not a reading.

!!! warning "Where it breaks"

    A number in a keynote slide, with no eval named, is not yet a claim you can file. Find the card or drop the number.

    A claim from a year ago about "the model" is about a snapshot. The name may now point somewhere else.

!!! example "Your turn"

    A blog says the agent is "90 percent better." The post never says on what, against what, or on which date.

!!! question "Check yourself"

    What do you put on the list?

??? success "Answers"

    Nothing, until you find the eval, the baseline, and the date. "90 percent better" with no scope is not a claim. It is a headline.

## Go further

- [Open and proprietary models](open-and-proprietary-models.md)
