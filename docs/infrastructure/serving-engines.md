---
title: "Serving engines"
description: "An engine is a scheduler and a set of kernels. No engine is faster on every shape of traffic."
---

!!! abstract "You can explain"

    An engine is a scheduler and a set of kernels. No engine is faster on every shape of traffic.

## See it

One server, many requests, one model. A long prompt wants a lot of compute. A short decode wants the weights to move. A shared system prompt wants yesterday's cache.

vLLM's paper ([Kwon et al.](https://arxiv.org/abs/2309.06180)) is PagedAttention: the cache is blocks, not one contiguous slab reserved for the maximum length. SGLang's paper is RadixAttention: shared prefixes live in a tree, so a repeated prefix is one copy. [TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/latest/features/paged-attention-ifb-scheduler.html) is NVIDIA's engine. Its scheduler documents in-flight batching, which it also calls continuous batching, and chunked context, which it also calls chunked prefill.

NVIDIA NIM is a container that serves a model behind an API. Nemotron is NVIDIA's model family. The package name does not tell you which of these engines, which precision, or which batch is inside.

## Three moves

1. **Page the cache.** Reserve blocks as the sequence grows. A request that ends gives the blocks back. The waste Kwon et al. removed was the empty tail of a reservation you might never use.
2. **Reuse the prefix.** A radix cache or an automatic prefix cache hits when the leading tokens match and the replica still holds them. One changed token is a miss. This is the routing page's key, implemented inside the engine.
3. **Keep the GPU busy without freezing decode.** [Orca](https://www.usenix.org/conference/osdi22/presentation/yu) (Yu et al.) schedules at each iteration, so a finished request leaves and a new one joins without waiting out a batch. A long prefill can still block those iterations. [Chunked prefill](https://arxiv.org/abs/2308.16369) (Agrawal et al.) breaks the prompt into chunks and interleaves them with decode. TensorRT-LLM's chunked context is that idea in their scheduler.

!!! warning "Where it breaks"

    A leaderboard that used a different model, precision, prompt length, answer length, concurrency, and GPU. The engine that won it is not the engine that wins your traffic.

    A package that hides the engine. Compare a NIM to a vLLM process only after you know the kernel, the batch, and the card inside the package.

!!! example "Your turn"

    Nine tenths of every request is the same system prompt. Someone proposes a new kernel and does not mention the prefix cache.

!!! question "Check yourself"

    What removes the repeated prefill, and what does not?

??? success "Answers"

    A prefix cache, if the prefix matches and the replica still holds it. A faster kernel shortens the work. It does not skip the work. A restart drops the cache, and the next call pays prefill again.

## Go further

- [Zheng et al., SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)
- [vLLM](https://github.com/vllm-project/vllm)
- [Quantisation, speculative decoding, and parallelism](quantisation-speculative-decoding-and-parallelism.md)
