---
title: "Prefill, decode, the KV cache, and sampling"
description: "Reading the prompt and writing the answer are two different jobs. The cache is why the second can be fast."
---

!!! abstract "You can explain"

    Reading the prompt and writing the answer are two different jobs. The cache is why the second can be fast.

## See it

A prompt of 1,000 tokens arrives. Prefill runs attention over those tokens and produces the first next-token distribution. That work can be parallel in the length of the prompt. Then the model emits one token, and then another. Each new token is decode. Decode is serial: token n+1 needs token n.

At every layer the attention needs the keys and values of earlier tokens. Recomputing them on every new token would redo the prompt. The KV cache stores them. Kwon et al. (2023) built a serving system around that fact, and around the waste of reserving one huge contiguous cache per request. Their point for this page is the simpler one: the cache is why decode does not start the prompt over.

Sampling is how you turn the distribution into a token. Take the largest, or draw. Temperature, from the distributions page, only changes the draw.

## Three moves

1. **Prefill.** Read the prompt. Pay a cost that grows with prompt length. In the original attention, that cost grows with the square of the length.
2. **Decode.** One new token at a time. Each step reads the cache and appends one new key and value.
3. **Sample.** Greedy, or a draw. The cache does not care which. The next step's query does.

!!! warning "Where it breaks"

    A long prompt makes prefill the slow part, even when decode is cheap. A long answer makes decode the slow part, even when the prompt was short. Measure them separately.

    A cache that was built for a different prefix is the wrong memory. Change the prefix and the cache does not apply.

!!! example "Your turn"

    Suppose, as a toy and not a measurement, that prefill of this prompt takes 200 ms and each decoded token takes 20 ms. The answer is 50 tokens.

!!! question "Check yourself"

    How long is the answer after the prompt has been read, and which phase was the 200 ms?

??? success "Answers"

    50 times 20 ms is 1 second of decode. The 200 ms was prefill, before the first token. Time to the first token includes prefill. Time for the rest is decode.

## Go further

- [Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [Explanations and faithful reasoning](../trust/explanations-and-faithful-reasoning.md)
