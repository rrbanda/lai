---
title: "Reading NVIDIA’s public record"
description: "A short list of primary pages from NVIDIA, checked against what NVIDIA itself published."
---

!!! abstract "You can explain"

    A short list of primary pages from NVIDIA, checked against what NVIDIA itself published.

## See it

NVIDIA publishes product specifications, architecture notes, and a developer blog. A chip's memory and a library's behaviour are claims on those pages, dated like any other claim.

A keynote number is a lead. The specification page is the record. If the slide says one bandwidth and the product brief says another, you file the brief and note the slide. You do not average them.

## Three moves

1. **Start from their pages.** The developer blog and the product documentation, not a recap that dropped the footnote.
2. **Separate the chip from the library.** A GPU spec does not describe what a framework achieves on it. A library post does not describe the chip. Write which one you read.
3. **Date the snapshot.** Hardware revisions and software versions move. A note from a year ago is about that version. Say so in the list.

!!! warning "Where it breaks"

    A benchmark they published was run on their setup. It is evidence about that setup. It is not your cluster until you reproduce it.

    A marketing diagram of a stack is not a guarantee that every box in the diagram is in the product you can download.

!!! example "Your turn"

    You want the memory of a specific card before you buy it.

!!! question "Check yourself"

    Which page do you cite, and what do you do with a different number from a talk?

??? success "Answers"

    Cite the product specification from NVIDIA, with the date you read it. Record the talk's number only as a disagreement, not as a second fact. The spec is the claim.

## Go further

- [NVIDIA Developer Blog](https://developer.nvidia.com/blog/)
- [How to read a lab’s public record](how-to-read-a-labs-public-record.md)
