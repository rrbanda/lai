---
title: "Workflows and agents"
description: "A workflow follows steps you wrote. An agent chooses the next step."
---

!!! abstract "You can explain"

    A workflow follows steps you wrote. An agent chooses the next step.

## See it

A workflow for a refund: classify the ticket, look up the order, apply the rule you wrote, draft the reply. The path is code. The model fills a slot.

An agent for the same desk: the model decides whether to look up the order, ask a follow-up, or refuse. Anthropic's definition, in "Building effective agents," is this split. Workflows orchestrate models and tools through paths you wrote. Agents let the model direct its own process and tool use.

They recommend starting with the simplest thing that works, and adding an agent only when the path cannot be written down in advance.

## Three moves

1. **A workflow.** You name the steps and the branches. The model does a bounded job inside a step. You can test the step.
2. **An agent.** The model picks the next tool from the ones you exposed, sees the result, and picks again, until a stop. The path can differ every run.
3. **The choice.** A fixed task with a known path wants a workflow. A task whose steps depend on what comes back can justify an agent. Flexibility is the point, and it is also the cost.

!!! warning "Where it breaks"

    An agent on a task you could have written as three steps is harder to test and easier to surprise.

    A workflow with a branch you forgot is a stuck ticket. The model will not invent the branch unless you put an agent there on purpose.

!!! example "Your turn"

    The rule is: if the order is under 30 days, refund it. Otherwise refuse.

!!! question "Check yourself"

    Is this a workflow or an agent, and what is the model allowed to decide?

??? success "Answers"

    A workflow. The branch is yours. The model may extract the order date, or draft the refusal. It does not get to invent a third policy.

## Go further

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Choosing what stays in context](choosing-what-stays-in-context.md)
