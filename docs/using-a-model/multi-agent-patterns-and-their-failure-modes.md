---
title: "Multi-agent patterns and their failure modes"
description: "Splitting work across agents helps when the jobs are separate, and costs you when they are not."
---

!!! abstract "You can explain"

    Splitting work across agents helps when the jobs are separate, and costs you when they are not.

## See it

Anthropic's research system uses a lead agent and subagents. The lead splits a broad question into parts. The subagents search in parallel and return notes. The lead writes the answer.

On their internal research evaluation they report that a multi-agent setup outperformed a single agent by 90.2%. They also write that the gain is mostly from spending more tokens: in a separate browsing evaluation, token use alone accounted for 80% of the performance variance they analysed. In their data, multi-agent runs used about 15 times as many tokens as chat.

The pattern helps when the subtasks do not depend on each other. It is an expensive way to do a job one agent could have finished.

## Three moves

1. **Split only independent work.** "Find the board of company A" and "find the board of company B" can run together. "Edit chapter 2 given chapter 1" cannot.
2. **Write the handoff.** A subagent returns a bounded note. The lead does not inherit the subagent's whole transcript unless you choose to pay for it.
3. **Count the tokens.** Anthropic's account is that the extra performance came largely from doing more work, not from a free coordination trick.

!!! warning "Where it breaks"

    Two agents given the same vague goal will redo each other's work, or contradict each other. Someone has to reconcile.

    A 90.2% figure is their result on their internal eval, with the models they named. It is not a multiplier you can put in a plan.

!!! example "Your turn"

    The only source is one contract. The question is what it says about renewal.

!!! question "Check yourself"

    Why is a team of agents the wrong shape?

??? success "Answers"

    The answer is in one document. Splitting it adds coordination and tokens, and the subagents have nothing independent to do. One agent, one retrieval, one quote.

## Go further

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Durable runs](durable-runs.md)
