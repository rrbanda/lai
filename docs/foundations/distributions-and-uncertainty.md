---
title: "Distributions and uncertainty"
description: "A model’s answer sits in a spread, and the spread is part of the answer."
---

!!! abstract "You can explain"

    A model’s answer sits in a spread, and the spread is part of the answer.

## See it

A language model does not emit one next token. It emits a score for each token in the vocabulary. Softmax turns those scores into numbers that add to 1.

Toy scores, not a real model: `Paris` has score 2, `Lyon` has score 0.

`e² / (e² + e⁰)` is about `7.389 / 8.389`, so about 0.88 for Paris and 0.12 for Lyon.

Temperature divides the scores before softmax. At temperature 2 the scores become 1 and 0, and Paris falls to about 0.73. A higher temperature makes the spread flatter. Temperature 1 leaves the scores alone.

## Three moves

1. **Scores.** The network ends in one number per token. These are not probabilities yet.
2. **Softmax.** Exponentiate each score and divide by the total, so the results are positive and add to 1.
3. **A pick.** Greedy decoding takes the largest. Sampling draws from the spread. Temperature, and cuts such as top-p, change that draw. They do not add knowledge.

!!! warning "Where it breaks"

    A large probability on a token is not a calibrated chance that the fact is true. The spread is over tokens the model might print. A model can be peaked and wrong.

    Lowering the temperature makes the text more repetitive. It does not make the claim more true.

!!! example "Your turn"

    Scores 0 and 0. Softmax gives one half each, because `e⁰ = 1`. Write that down before you trust a "confidence" percentage that a product shows you. Ask what it is a percentage of.

!!! question "Check yourself"

    What does temperature change, and what does it leave alone?

??? success "Answers"

    It rescales the scores before the softmax, so the pick is more peaked or more flat. It does not look up a fact, and it does not turn a token probability into a probability that the world is that way.

## Go further

- [Holtzman et al., The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751)
- [Andrej Karpathy, Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY)
- [nanoGPT](https://github.com/karpathy/nanoGPT)
- [Vectors, matrices, and embeddings](vectors-matrices-and-embeddings.md)
