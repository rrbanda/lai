---
title: "Autonomy and trust"
description: "You choose what it may do alone, and a person has to be able to stop it."
---

!!! abstract "You can explain"

    You choose what it may do alone, and a person has to be able to stop it.

## See it

Autonomy is a list, not a mood. These actions may run with no one watching. These actions stop and ask. These actions do not exist.

Anthropic's note on containing their agent products separates two limits. One is a person in the loop: the action waits for approval. They report that in their telemetry, users approved roughly 93 percent of permission prompts, and they say a probabilistic check still has a miss rate. The other limit is containment: the environment bounds the damage even when the action runs. Approval without a box, and a box without a stop, are different designs. A sentence in the prompt is neither.

## Three moves

1. **Write the list.** Unattended, ask, and absent. Put irreversible and cross-tenant actions in ask or absent. Review the list when you add a tool.
2. **A stop that works.** A person, or a policy, can halt the loop and revoke the credential. A stop that the agent can talk its way past is a prompt.
3. **A box under the list.** Even the unattended actions run somewhere that cannot reach what the list did not name. Containment is that box. It is how you limit the miss, not how you pretend the miss rate is zero.

!!! warning "Where it breaks"

    An approval prompt people accept by habit is not a review. Their 93 percent figure is a warning about that habit, measured in one product, not a universal constant.

    Autonomy that grows because the model got better, with no new list, is the old list plus actions you did not choose.

!!! example "Your turn"

    You add a tool that can send mail. Nothing else changes.

!!! question "Check yourself"

    Where does send-mail go on the list, and what else has to be true before it runs unattended?

??? success "Answers"

    It starts as ask, or absent. Unattended is a later decision, after you can name the damage and the box around it. Adding the tool does not add the permission.

## Go further

- [Anthropic, How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude)
- [Computer-use agents](computer-use-agents.md)
