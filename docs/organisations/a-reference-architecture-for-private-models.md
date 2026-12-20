---
title: "A reference architecture for private models"
description: "Private weights, a hybrid, and a vendor API are different places for the model to sit."
---

!!! abstract "You can explain"

    Private weights, a hybrid, and a vendor API are different places for the model to sit.

## See it

Three places a call can go.

The weights run in a network you operate. You hold the file, the machines, and the logs. You also hold the patching, the capacity, and the bill for idle chips.

A vendor API runs the weights in their network. You send a prompt and get tokens. You do not have the file. They can change the behaviour behind a name unless you pin a snapshot. Their staff and their subprocessors are in the path of the prompt.

A hybrid splits the calls. A private model handles the prompts that cannot leave. The API handles the rest. The gateway is what keeps a private prompt from taking the wrong route.

## Three moves

1. **Draw the data line.** Which prompts, documents, and logs may leave the network. Write it down before you pick a vendor feature.
2. **Pick the place per call, not per slogan.** "We use private models" is false if one service still posts the confidential document to an API. The route is the architecture.
3. **Log where it went.** A record of model, route, and token count is how you notice the line was crossed. A diagram is not that record.

!!! warning "Where it breaks"

    A private deployment of a model you did not evaluate is private and unmeasured. The location does not supply the quality.

    A hybrid with a default route of "the API" will send the private prompt there the first time a developer forgets the tag.

!!! example "Your turn"

    The contract says customer documents stay in your network. A developer calls the vendor API because the private model was busy.

!!! question "Check yourself"

    Which rule did the call break, and what should have happened instead?

??? success "Answers"

    The data line. The call should have waited, failed, or run on the private model. Busy is not a reason to move the document. The gateway is what makes that automatic.

## Go further

- [An AI gateway](../infrastructure/an-ai-gateway.md)
- [Autonomy and trust](../building/autonomy-and-trust.md)
