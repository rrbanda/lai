---
title: "Reading OpenAI’s public record"
description: "A short list of primary pages from OpenAI, checked against OpenAI’s own index."
---

!!! abstract "You can explain"

    A short list of primary pages from OpenAI, checked against OpenAI’s own index.

## See it

OpenAI publishes research notes, system cards, and a Model Spec. They are different kinds of page. A system card says what they evaluated before a deployment, and what they found, including limits. The o1 system card is one of these: it says the model is trained with reinforcement learning to reason in a chain of thought, and it treats whether that chain reflects the model's thinking as an open question. The Model Spec is a written behaviour document, not an eval result. A research note is neither a card nor the spec.

Your list keeps them apart. A sentence from a launch post does not get filed as if it were the system card.

## Three moves

1. **Pick the genre.** System card, model spec, or research note. Write the genre next to the claim so you do not treat a behaviour document as a measurement.
2. **Use their index.** Start from OpenAI's research pages, not from a recap. If the card is a PDF, cite the PDF.
3. **Keep the open questions.** A card that says a question is open is a claim that it is open. Closing it in your notes is a different claim, and it is yours, so label it as yours.

!!! warning "Where it breaks"

    Model names get reused and revised. A card for one snapshot does not describe the next snapshot with the same family name.

    The Model Spec tells you what they say a model ought to do. It does not tell you that a particular run did it. That is an eval.

!!! example "Your turn"

    You want to claim that a reasoning model's written chain is the cause of its answer.

!!! question "Check yourself"

    What does the o1 system card allow you to write?

??? success "Answers"

    That they train the model with reinforcement learning to produce a chain of thought, and that whether the chain reflects the thinking is an open question in that card. You do not get to file the chain as the cause. That would close a question they left open.

## Go further

- [OpenAI research](https://openai.com/research)
- [OpenAI, Introducing the Model Spec](https://openai.com/index/introducing-the-model-spec)
- [Reading Anthropic’s public record](reading-anthropics-public-record.md)
