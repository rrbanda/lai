---
title: "Scale, availability, and confidential inference"
description: "More replicas, a plan for a dead machine, and a machine that hides the call from its operator are three different promises."
---

!!! abstract "You can explain"

    More replicas, a plan for a dead machine, and a machine that hides the call from its operator are three different promises.

## See it

Three sentences people use as if they were one.

"We can take more traffic" is scale. Add replicas, or add batching, until the clocks from the serving page hold.

"A dead machine does not take the service down" is availability. More than one replica, on more than one machine, and a way to stop sending traffic to the dead one.

"The operator of the machine cannot read the prompt or the weights" is confidential inference. Anthropic describes a design that uses trusted virtual machines so model weights and user data can be protected from the host. A second replica does not do this. A replica is a copy. The host of either copy can see the copy, unless the confidential mechanism says otherwise.

## Three moves

1. **Scale.** Capacity for the load you named. A load test is the evidence.
2. **Availability.** Failure of one machine is in the design. Health checks remove it from the route. A single replica has no availability story beyond "the machine stays up."
3. **Confidentiality.** A hardware or VM boundary with a stated threat: who is not supposed to see the weights and the prompts. Read that threat. "Encrypted" without a who is not a promise.

!!! warning "Where it breaks"

    Three nines of uptime do not hide a prompt from the host. A confidential VM that is down is not available. You can want all three. You cannot get one by buying another.

    A trusted VM still has a key ceremony and a software stack you have to trust. Anthropic's note is a design, not a claim that the host vanished.

!!! example "Your turn"

    You add a second replica on the same hypervisor, with no confidential computing.

!!! question "Check yourself"

    Which of the three promises did you just make?

??? success "Answers"

    Availability, and only against the failure of one guest. Not scale, unless the load needed it. Not confidentiality. The hypervisor still sees both guests.

## Go further

- [Anthropic, Confidential Inference via Trusted Virtual Machines](https://www.anthropic.com/research/confidential-inference-trusted-vms)
- [Inference-aware routing](inference-aware-routing.md)
