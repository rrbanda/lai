---
title: "Serving a model and measuring it"
description: "A server speaks a request format. The numbers that matter are time to the first token, and tokens per second under load."
---

!!! abstract "You can explain"

    A server speaks a request format. The numbers that matter are time to the first token, and tokens per second under load.

## See it

A client sends a prompt and reads a stream of tokens. Two clocks matter.

Time to first token is how long until the first token arrives. It includes prefill, queueing, and whatever else happens before decode starts.

Tokens per second, after that, is decode as the user feels it. A single empty server and a busy server are different machines. A number measured with one request in flight does not describe the busy one. Queueing shows up in the first clock. Batching changes the second.

## Three moves

1. **A contract.** The server accepts a documented request and returns tokens, or an error with a status. A timeout is a response. A hang is not.
2. **Two clocks.** Report time to first token and decode speed separately. An average that mixes them hides which phase you broke.
3. **Under load.** Measure with the concurrency you expect. Say the batch size, the prompt length, and the answer length. A figure without those three is not a comparison.

!!! warning "Where it breaks"

    A benchmark on one short prompt will flatter a server that falls over on long ones. Prefill and the cache both depend on length.

    A mean with no tail hides the slow request. Use a high percentile as well as the average, the same way a service objective does.

!!! example "Your turn"

    One vendor quotes 100 tokens per second. They do not say the concurrency.

!!! question "Check yourself"

    What question do you ask before you use the number?

??? success "Answers"

    At what concurrency, prompt length, and answer length? A single-request number is a ceiling you will not see once the server has a queue.

## Go further

- [Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [Prefill, decode, the KV cache, and sampling](prefill-decode-the-kv-cache-and-sampling.md)
