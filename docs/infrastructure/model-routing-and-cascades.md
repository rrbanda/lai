---
title: "Model routing and cascades"
description: "A small model can answer the easy calls and send the hard ones on."
---

!!! abstract "You can explain"

    A small model can answer the easy calls and send the hard ones on.

## See it

Most calls are easy. A few are not. A cascade runs the cheap model first. If a signal says the answer is unsure, it calls the expensive model. Chen et al. (2023) studied this as a way to spend fewer calls to a costly model and keep quality on the cases they measured. The saving is real only when the router sends the right calls onward.

The signal can be the cheap model's own probability, a checker, or a rule you wrote. Each one fails differently.

## Three moves

1. **A cheap pass.** The small model answers. You record its answer and whatever score you use as a signal.
2. **A gate.** Below the threshold, call the next model. Above it, return. The threshold is a cost decision. Move it and the bill moves.
3. **A stop.** The last model answers, or you refuse. A cascade with no last resort loops or returns the unsure answer as if it were sure.

!!! warning "Where it breaks"

    A confident wrong answer never escalates, if confidence is the gate. The cheap model is often confident and wrong on the same slice.

    A gate you tuned on the test set is the contamination problem again. Tune it on a held-out slice.

!!! example "Your turn"

    The cheap model answers every call and is never unsure. The expensive model is never called.

!!! question "Check yourself"

    What did you learn about quality?

??? success "Answers"

    Nothing about the calls the expensive model would have caught. You learned that your gate does not fire. Compare the two models on a labeled set before you trust the silence.

## Go further

- [Chen et al., FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176)
- [Quantisation, speculative decoding, and parallelism](quantisation-speculative-decoding-and-parallelism.md)
