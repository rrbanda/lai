---
title: "GPUs and memory math"
description: "The chip’s speed and its memory are different limits. The weights and the cache have to fit."
---

!!! abstract "You can explain"

    The chip’s speed and its memory are different limits. The weights and the cache have to fit.

## See it

A chip advertises a rate of arithmetic and a rate of moving bytes. Decode of one request, with a small batch, often waits on the bytes. The weights have to be read to produce a token. Arithmetic units sit idle while the memory delivers them.

Williams, Waterman, and Patterson (2009) drew this as a roofline. Operational intensity is operations per byte that reaches memory. A kernel hits the chip's peak arithmetic or the memory bandwidth, whichever bound is lower. A decode step with a small batch sits on the memory side of that roof.

The weights have to fit, and so does the KV cache. Take 7 billion parameters at 2 bytes: 14 gigabytes, using 10⁹ bytes to the gigabyte, for weights. A cache for a long prompt and a large batch can be as big a resident as the weights. If the sum exceeds the card, the run does not get slower. It does not start, or it spills and then gets slower in a way you did not plan.

## Three moves

1. **Fit.** Weights, cache, and activations have to live somewhere the kernel can use. "The card has 24 gigabytes" is a budget. Add the terms before you pick the model.
2. **Move.** When the batch is small, the limit is often how fast weights move, not how fast the chip multiplies. A faster multiplier does not help a step that is waiting on memory.
3. **Batch.** More requests at once reuse the weights that were just loaded. Throughput goes up. Latency for one request can get worse, because it waits for the batch. Those are different goals.

!!! warning "Where it breaks"

    Counting only the weights undercounts the card. A context window you advertised is a cache you have to store.

    A utilisation number from training is not a utilisation number from decode. The two jobs hit different limits.

!!! example "Your turn"

    Weights are 14 gigabytes. The card has 24. You plan a cache of 12 gigabytes.

!!! question "Check yourself"

    Does it fit?

??? success "Answers"

    No. 14 plus 12 is 26, before activations and the runtime. Cut the cache, the batch, the precision, or the model. Do not discover this at request time.

## Go further

- [Williams, Waterman, and Patterson, Roofline](https://cacm.acm.org/research/roofline-an-insightful-visual-performance-model-for-multicore-architectures/)
- [Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [Model routing and cascades](../infrastructure/model-routing-and-cascades.md)
