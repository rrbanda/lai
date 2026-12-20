---
title: "Retrieval"
description: "Search finds a passage and puts it in the call. The model does not gain a library."
---

!!! abstract "You can explain"

    Search finds a passage and puts it in the call. The model does not gain a library.

## See it

Lewis et al. (2020) named the pattern retrieval-augmented generation. A retriever selects documents. A generator writes the answer conditioned on those documents.

You have a policy manual. The user asks about parental leave. Search returns two paragraphs. Those paragraphs are inserted into the call. The model writes an answer from them. The weights did not change. Next time, if you do not insert the paragraphs, the model is back to whatever was in the weights.

## Three moves

1. **Index.** Break the corpus into passages and store them so a query can find a few. Embeddings, keywords, or both. Anthropic's contextual-retrieval note adds a short explanation of the surrounding document onto each passage before indexing, because a passage alone is often ambiguous.
2. **Fetch.** Take the top passages. They can be the wrong ones. A reranker is a second pass that reorders them. It is still search, not knowledge.
3. **Condition.** Put the passages in the call, with their source. Ask the model to answer from them and to say when they do not contain the answer.

!!! warning "Where it breaks"

    The model will answer from a wrong passage if you do not require it to refuse. A fluent answer is not evidence the passage was relevant.

    A passage the user is not allowed to see is a leak once it is in the call, even if the final answer looks harmless.

!!! example "Your turn"

    Search returns a paragraph about unpaid leave. The question was about paid parental leave.

!!! question "Check yourself"

    What do you want the model to say?

??? success "Answers"

    That the retrieved notes do not contain the paid-leave rule. Not a guess that fills the gap. The paragraph that came back is about a different benefit.

## Go further

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Plugins and distribution](plugins-and-distribution.md)
