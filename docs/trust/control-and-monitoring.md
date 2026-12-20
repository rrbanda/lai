---
title: "Control and monitoring"
description: "Oversight is a second system that can stop the first one. It is not a sentence in the prompt."
---

!!! abstract "You can explain"

    Oversight is a second system that can stop the first one. It is not a sentence in the prompt.

## See it

The agent proposes an action. A different system, which the agent does not get to edit, decides whether the action runs. That is a control. A line in the prompt that says "do not do anything dangerous" is a request. The agent can read it and still emit the action. Only the outer system can decline to run it.

Greenblatt et al. (2023) set this out as a control problem: an untrusted model proposes actions, a trusted monitor looks at them, and a human can be brought in. The monitor has to be able to stop the action. A monitor that only writes a report after the action has run is a log.

## Three moves

1. **A separate decider.** The code that executes tools is not the model. It has an allow list and a way to say no.
2. **A monitor that can halt.** Score the proposed action before it runs. If the monitor fails open, a missed alarm is an executed action.
3. **A person on the actions you named.** Approval for the irreversible ones. Anthropic has described human approval and containment as two different ways to limit blast radius. Approval is a decision. Containment is a box. You can use both. Neither is a sentence.

!!! warning "Where it breaks"

    A monitor that is the same model, with the same instructions, will share the same blind spot. Use a check that does not depend on the model agreeing with you.

    An approval prompt that people accept without reading is a log of clicks. Anthropic reported users approving the great majority of permission prompts in one of their products. A prompt is not a review unless someone can refuse it.

!!! example "Your turn"

    Put "never delete a file" in the system prompt, and leave the delete tool connected.

!!! question "Check yourself"

    What stops the deletion if the model asks for it anyway?

??? success "Answers"

    Nothing in that design. Remove the tool, or put a decider in front of it that does not consult the model. The sentence is not the stop.

## Go further

- [Greenblatt et al., AI Control: Improving Safety Despite Intentional Subversion](https://arxiv.org/abs/2312.06942)
- [Specification gaming and sycophancy](specification-gaming-and-sycophancy.md)
