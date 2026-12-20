---
title: A neuron, a loss, and gradient descent
description: A neuron is a weighted sum and a bend. Training pushes that sum toward a number you chose.
---

!!! abstract "You can explain"

    A neuron is a weighted sum and a bend. Training pushes that sum toward a number you chose.

## See it

You already know a weighted average. Here it is with a target.

Inputs 1 and 0. Weights 0.5 and −0.2. Bias 0.1. Target 1.

The sum is 1 × 0.5 + 0 × −0.2 + 0.1 = 0.6. Squared error is (0.6 − 1)² = 0.16.

Raise the first weight from 0.5 to 0.6. The sum becomes 0.7 and the error becomes 0.09. The error fell. Lower that weight and the error rises. Training is that nudge, measured and repeated.

## Three moves

1. **Sum.** Multiply each input by a weight, add the products, add a bias.
2. **Bend.** An activation keeps a useful part of that sum and throws the rest away. ReLU keeps positive numbers and turns the rest into zero. A stack of sums with no bend is still one straight boundary.
3. **Step.** A loss is one number for how wrong the output was. Gradient descent moves each weight a little so that number gets smaller. The gradient is the direction. The step size is how far.

!!! warning "Where it breaks"

    Descent improves the loss you wrote. If that number scores the wrong outcome, you get a model that is good at the wrong thing.

    A tiny step barely moves. A large step can jump past the bottom and make the loss worse.

!!! example "Your turn"

    Run the same sum. Then change one weight and watch the loss.

    ```python
    inputs = [1, 0]
    weights = [0.5, -0.2]
    bias = 0.1
    target = 1

    total = inputs[0] * weights[0] + inputs[1] * weights[1] + bias
    loss = (total - target) ** 2
    print(total, round(loss, 2))
    ```

!!! question "Check yourself"

    You lowered the loss. What can still be wrong?

??? success "Answers"

    The loss may score the wrong outcome, so you got better at the wrong thing. Or the step was the wrong size: too small to matter, or so large that the loss went up. Or there is no bend, so more layers are still one weighted sum.

## Go further

- [Michael Nielsen, Neural Networks and Deep Learning, chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html)
- [Grant Sanderson, But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk)
- [Andrej Karpathy, micrograd](https://github.com/karpathy/micrograd)
