---
title: "Open and proprietary models"
description: "Weights you can download and weights behind an API fail in different places."
---

!!! abstract "You can explain"

    Weights you can download and weights behind an API fail in different places.

## See it

Downloadable weights sit on a disk you control. You can run them with no network, inspect the file, and keep the snapshot. You pay for the machines, and the licence may still forbid a use. A file you can download is not a grant to do anything with it. Read the licence.

An API keeps the weights on the vendor's side. You send a prompt. They can change the model behind a name, rate-limit you, or log the prompt under their policy. You cannot diff the weights. You can pin a snapshot only if they offer one.

The failures differ. The file fails when your card is too small, your licence forbids the use, or you never evaluated the snapshot. The API fails when the name moves, the service is down, or the prompt was not supposed to leave your network.

## Three moves

1. **Say which one you mean.** "Open" is used for weights you can download, for source you can read, and for a licence that permits use. Those are three different facts. State the one you have.
2. **Pin the snapshot.** A digest for a file. A dated model id for an API. An unpinned name is a dependency that changes under you.
3. **Put the data on the right side.** A prompt that cannot leave does not go to the API. A weight file you are not allowed to host does not go on your disk. The licence and the data line are both constraints.

!!! warning "Where it breaks"

    A downloaded weight file with no evaluation is not safer than an API. It is unmeasured and local.

    An API demo from last month is not a description of the model that answers today, unless you pinned it and retested.

!!! example "Your turn"

    You downloaded a weight file. The licence forbids commercial use. Your service is commercial.

!!! question "Check yourself"

    What do you have, and what do you not have?

??? success "Answers"

    You have a file. You do not have permission to use it in that service. Download was not the licence. Pick a model whose licence covers the use, or do not ship it.

## Go further

- [Long-horizon agents](long-horizon-agents.md)
