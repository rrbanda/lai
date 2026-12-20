---
title: "Lab release policy"
description: "A release policy says what must be measured before a capability ships."
---

!!! abstract "You can explain"

    A release policy says what must be measured before a capability ships.

## See it

A lab can publish a bar. OpenAI's Preparedness Framework is one public example: a written account of how they track certain capabilities and what has to be true before deployment. The useful part, for a reader, is not the brand. It is the shape. A capability is named. A measurement is named. A decision waits on the measurement.

A blog post that announces a model is not that policy. The policy is the page that says what would have blocked the announcement.

## Three moves

1. **Name the capability.** "Better at coding" is not a bar. A task suite, a threat, or a misuse you refuse to ship is a bar.
2. **Name the measurement.** Which eval, run by whom, on which snapshot. A number with no suite is a mood.
3. **Name the decision.** Ship, don't ship, or ship inside a limitation. The limitation is part of the release. "We will be careful" is not.

!!! warning "Where it breaks"

    A framework that is updated after the launch, to match what you already did, is a press release. The bar has to exist before the decision.

    Copying a lab's categories into your company does not copy their measurements. You still have to run the ones that match your system.

!!! example "Your turn"

    You are about to turn on a tool that can move money. You have a demo and no eval.

!!! question "Check yourself"

    What is missing from the release, in the shape above?

??? success "Answers"

    The measurement and the decision that waits on it. The demo is not the bar. Write the eval that would block the launch, run it, and record the result against the snapshot you are shipping.

## Go further

- [OpenAI, Our updated Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework)
- [Audit trails and governance frameworks](audit-trails-and-governance-frameworks.md)
