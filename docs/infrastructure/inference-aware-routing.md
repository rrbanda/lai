---
title: "Inference-aware routing"
description: "A router can send a request to a replica that already holds the prefix."
---

!!! abstract "You can explain"

    A router can send a request to a replica that already holds the prefix.

## See it

Ten replicas each hold the model. A long system prompt is identical on every call. The first call to replica A pays prefill and fills A's KV cache for that prefix. The next call, if it lands on B, pays prefill again.

A router that knows where the prefix already sits sends the next call to A. The cache hit skips the repeated prefill. Kwon et al. describe the cache as the expensive state of a request. Routing is a decision about which copy of that state you reuse.

This is not the cascade on the earlier page. A cascade chooses a model. This chooses a replica of the same model. It is also not yet a split of prefill and decode onto different pools. That split pays a cache transfer, and it is the [disaggregation page](disaggregated-prefill-and-decode.md).

## Three moves

1. **Hash the prefix.** The part that repeats, often the system prompt and a stable document, is the key. A change of one token is a different key.
2. **Prefer the replica that has it.** Send the request there if that replica has room. If it is full, another replica is a miss, not an error.
3. **Measure the hit rate.** A router that claims affinity and never hits is a random router with extra machinery. Log hits and misses.

!!! warning "Where it breaks"

    Affinity pins load to the replicas that saw the popular prefix. One hot prompt can overload one replica while others sit idle. You need a spill rule.

    A cache on A is useless after A restarts. The next call pays prefill. Do not promise the latency of a hit on the cold path.

!!! example "Your turn"

    Every user shares one system prompt. You restart half the replicas.

!!! question "Check yourself"

    What happens to time to first token on the next call to a restarted replica?

??? success "Answers"

    It includes a full prefill. The prefix is not in that replica's cache anymore. The router should treat the miss as normal and fill the cache again.

## Go further

- [Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [Model serving on Kubernetes](model-serving-on-kubernetes.md)
