---
title: "Agent platforms"
description: "A platform runs agents for many tenants and keeps a policy between them and the tools."
---

!!! abstract "You can explain"

    A platform runs agents for many tenants and keeps a policy between them and the tools.

## See it

A platform runs the loop for many callers. The model proposes an action. The platform decides whether that action may run, as which tenant, against which tools.

A crowd of agents is a crowd of model calls. Shared prefixes, cache moves, and a separate prefill pool are how that crowd meets a latency budget. Those mechanisms are the inference pages. This page is the policy in front of the tools.

Anthropic's note on managed agents says harnesses encode assumptions that go stale as models change. They give one case. Claude Sonnet 4.5 would stop early as it sensed the context limit, which they called context anxiety, and a harness reset was added for it. Claude Opus 4.5 did not show that behaviour. The same harness was wrong for the next model. Their point is to keep a stable interface between the model and the hands, so the harness can change without every tenant rewriting the tools.

## Three moves

1. **A tenant.** The run has an identity, a quota, and a set of tools. Another tenant's tools are not in the list.
2. **A policy in front of the hands.** The model can ask. The platform runs the tool only if the policy says so. A prompt is not the policy.
3. **A harness you can replace.** The loop, the memory, and the stop rules sit behind an interface. When a new model makes an old workaround pointless, or necessary, you change the harness once.

!!! warning "Where it breaks"

    A platform that gives every tenant the same admin tool has multi-tenancy in the brochure only.

    A harness tuned to one model's quirk will mis-handle the next model. The Sonnet and Opus case is that lesson. Retest the loop when you change the model. Do not assume the workaround still helps.

!!! example "Your turn"

    You added a context reset because one model stopped early. The next model does not.

!!! question "Check yourself"

    What do you retest, and what do you not leave in place out of habit?

??? success "Answers"

    Retest the loop on the new model. Remove the reset if it now cuts off work the model would have finished. The workaround was for a behaviour, not a permanent feature of agents.

## Go further

- [Anthropic, Scaling Managed Agents](https://www.anthropic.com/research/managed-agents)
- [An AI gateway](an-ai-gateway.md)
