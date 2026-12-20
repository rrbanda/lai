---
title: "Reasoning models and test-time compute"
description: "Some models spend extra tokens thinking. That spend is a cost you choose."
---

!!! abstract "You can explain"

    Some models spend extra tokens thinking. That spend is a cost you choose.

## See it

One way to spend compute at test time is to draw several answers and keep the one a checker accepts. Another is to train the model to produce a long chain of thought before the answer.

OpenAI's o1 system card says the o1 series is trained with large-scale reinforcement learning to reason using chain of thought, and that the model can produce a long chain of thought before it responds. That extra text is test-time compute. You pay for it in tokens and in latency.

## Three moves

1. **Samples.** Draw more than once. A checker, or a vote, picks. This needs no special training. It fails when every sample shares the same mistake.
2. **A trained trace.** A model can be trained so that a longer reasoning trace is the behaviour you get. o1 is one public example of spending the compute inside the model rather than only in a loop you wrote.
3. **A budget.** The number of tokens, or the number of samples, is a knob. More is not free, and more is not automatically righter.

!!! warning "Where it breaks"

    A long trace can look like work and still not be why the answer was chosen. The o1 system card treats whether the chain of thought reflects the model's thinking as an open question.

    Extra samples do not help if the checker rewards the same error the model already makes.

!!! example "Your turn"

    A call costs you one unit per generated token. An immediate answer is 20 tokens. A traced answer is 2,000 tokens and is righter on a test you trust. A second sample of the short answer is another 20 tokens.

!!! question "Check yourself"

    Which spend do you pick if the short answer is already passing the test?

??? success "Answers"

    The short answer. The extra 1,980 tokens are a cost with no gain on a test that already passes. Spend the trace on the items the short answer gets wrong.

## Go further

- [OpenAI, o1 system card](https://cdn.openai.com/o1-system-card-20240917.pdf)
- [Distillation and synthetic data](distillation-and-synthetic-data.md)
