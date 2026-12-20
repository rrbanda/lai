---
title: "Verifiers and faithful reasoning"
description: "A checker can score the answer. The written reasoning is not always the reason."
---

!!! abstract "You can explain"

    A checker can score the answer. The written reasoning is not always the reason.

## See it

A verifier is a second model, or a program, that scores an answer. Cobbe et al. (2021) trained verifiers to judge solutions to grade-school maths problems, and used them to pick among many generated solutions.

The written steps are a different object. Anthropic's 2023 measurements of chain-of-thought faithfulness asked whether the stated steps are the model's actual reason. They report that faithfulness varies by task and, on the tasks they measured, declines in larger models.

A checker can accept a right final number while the paragraph above it is a story.

## Three moves

1. **Score the answer.** Compare it with a known result, a test, or a verifier trained to judge that kind of answer. This is a check of the product.
2. **Read the trace as a trace.** The paragraph is evidence only if you have measured that it tracks the computation. A fluent trace is not that measurement.
3. **Use the checker to choose.** Sampling several answers and keeping the one the verifier ranks highest spends test-time compute on selection. It does not make the trace faithful.

!!! warning "Where it breaks"

    A verifier trained on the same mistakes as the generator will prefer those mistakes.

    If you only check the final line, a wrong path with a right ending passes. If you need the path, say so in the test.

!!! example "Your turn"

    The answer is `4`. The trace says `2+2=5`, then `5-1=4`. The final line matches.

!!! question "Check yourself"

    Does a checker that only compares the final line pass this? Should yours?

??? success "Answers"

    A final-line checker passes it. Yours should fail it if the path matters. Write the check against the step you care about, not against the last token only.

## Go further

- [Cobbe et al., Training Verifiers to Solve Math Word Problems](https://arxiv.org/abs/2110.14168)
- [Anthropic, Measuring Faithfulness in Chain-of-Thought Reasoning](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)
- [Reasoning models and test-time compute](reasoning-models-and-test-time-compute.md)
