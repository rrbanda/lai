---
title: "Generalisation and overfitting"
description: "A model can memorise the examples and still be wrong on the next one."
---

!!! abstract "You can explain"

    A model can memorise the examples and still be wrong on the next one.

## See it

You fit a curve to two points, `(0, 0)` and `(1, 1)`. The straight line `y = x` hits both. So does a wiggle that passes through both and then flies off.

On those two points the training error is zero either way. At `x = 2` the line says 2. The wiggle can say anything. The next point is the test. A training error of zero did not decide it.

## Three moves

1. **Train.** The loss is measured on the examples you fit.
2. **Hold out.** A separate set, not used to choose the weights, is the check. If you tune on it, it stops being a test.
3. **The gap.** When training loss is low and the held-out loss is high, the model has fit the sample, including its accidents. That gap is overfitting.

Zhang et al. (2017) showed that the same kind of network can fit random labels on real images. Fitting the training set is not, by itself, evidence that a rule was learned.

!!! warning "Where it breaks"

    A test that leaked into training measures memory. The score can look like generalisation because the "next" example was not next.

    A small held-out set is noisy. One lucky split is not a law.

!!! example "Your turn"

    Write three training pairs: `cat → animal`, `dog → animal`, `car → machine`. Then ask what a pure lookup table does with `bus`. It has no answer. A rule about vehicles would. Say which of those two you would be testing.

!!! question "Check yourself"

    Training loss is zero. What do you still not know?

??? success "Answers"

    You do not know the loss on examples that did not choose the weights. Zero on the training set is compatible with having memorised it, which is why a network can also fit random labels.

## Go further

- [Zhang et al., Understanding Deep Learning Requires Rethinking Generalization](https://arxiv.org/abs/1611.03530)
- [Distributions and uncertainty](distributions-and-uncertainty.md)
