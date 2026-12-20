---
title: Infrastructure
description: How a model is served, scheduled, and paid for in chips.
---

How a model is served, scheduled, and paid for in chips.

- [Prefill, decode, the KV cache, and sampling](prefill-decode-the-kv-cache-and-sampling.md) — Reading the prompt and writing the answer are two different jobs. The cache is why the second can be fast.
- [Serving a model and measuring it](serving-a-model-and-measuring-it.md) — A server speaks a request format. The numbers that matter are time to the first token, and tokens per second under load.
- [Quantisation, speculative decoding, and parallelism](quantisation-speculative-decoding-and-parallelism.md) — You can shrink the weights, guess ahead, or split the model across chips.
- [Model routing and cascades](model-routing-and-cascades.md) — A small model can answer the easy calls and send the hard ones on.
- [GPUs and memory math](gpus-and-memory-math.md) — The chip’s speed and its memory are different limits. The weights and the cache have to fit.
- [Numerical formats and GPU generations](numerical-formats-and-gpu-generations.md) — A new generation changes the bits you can store and the memory you can fill. The name is not the speed.
- [Scale-up and scale-out](scale-up-and-scale-out.md) — Scale-up is the fast fabric between GPUs. Scale-out is the network between those domains.
- [Training parallelism](training-parallelism.md) — Parallelism chooses which tensor is split. The split chooses the message.
- [Model serving on Kubernetes](model-serving-on-kubernetes.md) — The cluster schedules the model onto machines that have the right chips.
- [Inference-aware routing](inference-aware-routing.md) — A router can send a request to a replica that already holds the prefix.
- [Serving engines](serving-engines.md) — An engine is a scheduler and a set of kernels. No engine is faster on every shape of traffic.
- [Disaggregated prefill and decode](disaggregated-prefill-and-decode.md) — Prefill and decode can run on different pools, if moving the cache is cheaper than the imbalance you remove.
- [Scale, availability, and confidential inference](scale-availability-and-confidential-inference.md) — More replicas, a plan for a dead machine, and a machine that hides the call from its operator are three different promises.
- [An AI gateway](an-ai-gateway.md) — The gateway is where identity, limits, and routing sit in front of the models.
- [Agent platforms](agent-platforms.md) — A platform runs agents for many tenants and keeps a policy between them and the tools.
- [An experiment loop](an-experiment-loop.md) — Change, measure, keep or revert. The record is part of the loop.
- [Releasing and versioning a model change](releasing-and-versioning-a-model-change.md) — A prompt, a weight file, and a config each need a version you can roll back.
