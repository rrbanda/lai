---
title: "Prompting, retrieval, or fine-tuning"
description: "Three ways to change what a model does, and they are not interchangeable."
---

!!! abstract "You can explain"

    Three ways to change what a model does, and they are not interchangeable.

## See it

You want answers about one company's leave policy, and the policy changes.

A prompt can say "quote the policy and refuse if it is not in the text I give you." That lasts for one call.

Retrieval finds a passage and puts it in the call. Lewis et al. (2020) called the pattern retrieval-augmented generation: a retriever picks documents, and the generator conditions on them. When the policy changes, you change the document, not the weights.

Fine-tuning changes the weights on examples. It is a reasonable way to teach a format you will repeat. It is a poor place to store a policy that will be edited next month.

## Three moves

1. **Prompt.** Instructions and examples in the call. No new weights. Bounded by the context window. Gone when the call ends, unless you send them again.
2. **Retrieve.** Search a corpus you maintain, then put the passages in the call. The model does not gain a library. It sees what you inserted. A passage can be wrong, stale, or not something this user may see.
3. **Fine-tune.** Update weights on a training set. Useful for a stable behaviour. A fact baked into weights has no date, and the next edit wants another training run.

!!! warning "Where it breaks"

    Fine-tuning on today's facts does not give you a source you can point at, and it goes stale.

    Retrieval without a check will quote a wrong passage in a confident voice. A prompt cannot hold a corpus that does not fit.

!!! example "Your turn"

    Take "the on-call rotation changed this morning."

!!! question "Check yourself"

    Which of the three do you touch, and what do you leave alone?

??? success "Answers"

    Change the document the retriever reads, or put the new rotation in the call. Leave the weights alone. A prompt that still contains yesterday's rotation is the bug, not a reason to fine-tune.

## Go further

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [From pretraining to an assistant](from-pretraining-to-an-assistant.md)
