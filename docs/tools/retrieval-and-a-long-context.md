---
title: "Retrieval and a long context"
description: "Sometimes the page fits in the window. Sometimes you should search, and then check who may see the passage."
---

!!! abstract "You can explain"

    Sometimes the page fits in the window. Sometimes you should search, and then check who may see the passage.

## See it

In September 2024 Anthropic wrote that a knowledge base under 200,000 tokens, which they called about 500 pages, could be put straight into the prompt, and that prompt caching made that cheaper. Past that, they said you want retrieval.

The number is theirs, for that moment and their models. It is not a permanent threshold. The decision is the same either way: can you afford to show this model this text, and will the model still find the relevant part if you do?

## Three moves

1. **Fit.** If the corpus is small enough that you have measured the model using it, put it in the call. You skip a retrieval failure mode. You still pay for the tokens, unless a cache hit covers the prefix.
2. **Search.** If it does not fit, or if putting it all in makes the answer worse, retrieve a few passages. Then the failure mode is the wrong passage, which you can test.
3. **Permission.** Before either path, drop passages this user may not see. A long window does not check access. A retriever does not either, unless you filter first.

!!! warning "Where it breaks"

    Stuffing the window because it fits can hide the one page that mattered in the middle of pages that do not. Measure that. Do not assume the 200,000-token note still describes your model.

    Retrieval that ignores permissions will fetch a passage from another tenant's documents if they share an index.

!!! example "Your turn"

    The whole handbook is 40 pages and this user may read all of it. The case archive is a million pages and this user may read one customer's.

!!! question "Check yourself"

    Which one do you put in the window, and which one do you search after a filter?

??? success "Answers"

    The handbook can go in the window, if you have checked that the model still answers from it. The case archive is searched, and the search is restricted to that customer's cases before anything is inserted.

## Go further

- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)
- [Retrieval](retrieval.md)
