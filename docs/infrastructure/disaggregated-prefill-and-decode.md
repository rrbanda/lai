---
title: "Disaggregated prefill and decode"
description: "Prefill and decode can run on different pools, if moving the cache is cheaper than the imbalance you remove."
---

!!! abstract "You can explain"

    Prefill and decode can run on different pools, if moving the cache is cheaper than the imbalance you remove.

## See it

Prefill of a long prompt is often compute-bound. Decode is often memory-bound. On one GPU those two jobs share a queue, so a long prompt delays the next token of everyone else.

Split them. A prefill pool reads prompts. A decode pool writes tokens. The cache has to move from one to the other before that request's decode can start. NVIDIA Dynamo's disaggregated serving does this in front of an engine: a router picks the workers, and [NIXL](https://docs.nvidia.com/nixl/getting-started/overview/) moves the cache. NIXL is a point-to-point transfer library. It moves bytes between GPU memory, host memory, and storage. It is not NCCL, and it does not run the training collectives.

[llm-d](https://llm-d.ai/docs/architecture) is a different layer with the same kind of boundary. Its architecture page puts a Kubernetes router, using the Gateway API inference extension, in front of model servers. vLLM is the default engine. SGLang and TensorRT-LLM are also listed. The router can pick a worker by prefix and by load. The engine still runs the forward pass.

Dynamo can drive those same engines. The question in a design is which process picks the worker and which process multiplies the matrices. The two orchestrators are not two answers to that question unless you have assigned the roles.

## Three moves

1. **Two pools.** Scale prefill with prompt volume. Scale decode with the number of generations in flight. The ratio is a measurement, not a default of one-to-one.
2. **Move the cache on purpose.** Decode of this request waits until its cache arrives. Dynamo's description overlaps that transfer with other requests' forward passes, so the GPU need not sit idle. The overlap does not make this request's first token earlier than the transfer.
3. **Route with locality and load.** KV-aware routing sends work where the prefix already is, unless that worker is full. Fetching a prefix from a peer is a win only when the fetch beats recomputing it. Dynamo states that condition for cache reuse. It is the same test as the transfer in move 2.

!!! warning "Where it breaks"

    The transfer can cost more than the imbalance you removed. A short prompt, a cache that was not the bottleneck, or a slow link makes the split slower than leaving prefill and decode together.

    A tier beyond GPU memory, host RAM or a disk, holds more cache and returns it later. Capacity is not a hit until the read is faster than prefill.

!!! example "Your turn"

    A toy, not a measurement. Prefill takes 50 ms. Moving the cache takes 80 ms. Decode was not waiting on prefill capacity.

!!! question "Check yourself"

    Does the split make this request faster?

??? success "Answers"

    No. You added 80 ms of transfer and removed a queue that was not the limit. Keep prefill and decode together, or make the move cheaper than the 50 ms, and measure again. Disaggregation is a response to an imbalance, not a default.

## Go further

- [NVIDIA Dynamo, Disaggregated serving](https://docs.nvidia.com/dynamo/knowledge-base/concepts/system-architecture/disaggregated-serving)
- [Inference-aware routing](inference-aware-routing.md)
