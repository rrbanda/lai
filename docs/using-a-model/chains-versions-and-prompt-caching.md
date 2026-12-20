---
title: "Chains, versions, and prompt caching"
description: "A long job can be several calls, and a repeated prefix does not have to be paid for twice."
---

!!! abstract "You can explain"

    A long job can be several calls, and a repeated prefix does not have to be paid for twice.

## See it

Call A writes a plan. Call B writes the draft from that plan. Call C checks the draft against a list of rules. That is a chain. The program, not the model, decides that B runs after A.

The system message and the rules are the same on every call. A prompt cache stores a repeated prefix so the model does not recompute it from scratch. In September 2024 Anthropic wrote that their prompt caching could cut cost by up to 90% and latency by more than half on cached prefixes. That is a vendor figure for that feature, not a law of caching.

The text of each step needs a version. A hash of the system message is enough to know whether Tuesday's run used the same instructions as Monday's.

## Three moves

1. **A chain.** Several calls, with your code passing the output of one into the next. Easier to test than one enormous call. A failure has a step number.
2. **A version.** Store the model name, the prompt hash, and the inputs. "Latest" is not a version you can roll back.
3. **A cache.** The repeated prefix is the part worth caching. Change one character of the prefix and the cache misses. The vendor decides what a hit costs.

!!! warning "Where it breaks"

    A cache hit returns the same prefix computation, not a fresher fact. If the prefix contains a policy that changed, the cache is serving the old one until you change the prefix.

    A chain hides a bad step when you only read the last call.

!!! example "Your turn"

    You change one word in the system message.

!!! question "Check yourself"

    What happens to the cache, and what do you write down so a later reader knows the run changed?

??? success "Answers"

    The prefix no longer matches, so that cache entry misses. You write the new prompt hash next to the run. The model name alone would have looked the same.

## Go further

- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)
- [Prompt anatomy](prompt-anatomy.md)
