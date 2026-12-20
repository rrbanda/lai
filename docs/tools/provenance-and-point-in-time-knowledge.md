---
title: "Provenance and point-in-time knowledge"
description: "A fact needs a source and a time. Without both, you cannot tell what was known then."
---

!!! abstract "You can explain"

    A fact needs a source and a time. Without both, you cannot tell what was known then.

## See it

Two toy sentences about one company, not a real filing. "Revenue was $10 million," dated March 2023. "Revenue was $40 million," dated March 2025.

Neither sentence is usable as "the revenue" until you keep the source and the date. A point-in-time question, "what did we know at the start of 2024?", has only the 2023 sentence. The 2025 sentence did not exist yet. The W3C PROV model is one public vocabulary for this: an entity, an activity that produced it, and an agent that was responsible.

## Three moves

1. **Source.** Store the document identifier with the passage. A sentence with no document is an unowned claim.
2. **Time.** Store when the document was published, and, if it matters, when you indexed it. Those are different times.
3. **The question's time.** "What is true now?" and "what was known then?" are different queries. The second one must ignore documents from after the cutoff.

!!! warning "Where it breaks"

    The model's weights have no document id and no date you can show a reader. An answer from the weights is not a sourced answer.

    A later edit to a page can change what "that URL" means. Keep the version you retrieved, not only the link.

!!! example "Your turn"

    Use the case above.

!!! question "Check yourself"

    The question is "what was the reported revenue at the start of 2024?" Which of the two sentences above are you allowed to use?

??? success "Answers"

    Only the March 2023 sentence. The March 2025 sentence is later than the question's time. Using it is look-ahead, even though the number is newer.

## Go further

- [W3C, PROV-Overview](https://www.w3.org/TR/prov-overview/)
- [Retrieval and a long context](retrieval-and-a-long-context.md)
