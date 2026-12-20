---
title: "Dense models, mixture-of-experts, and context length"
description: "Size, sparsity, and how much text fits are three different choices."
---

!!! abstract "You can explain"

    Size, sparsity, and how much text fits are three different choices.

## See it

A dense layer runs the same feed-forward network for every token. A mixture of experts keeps several feed-forward networks and a router. The Mixtral paper describes eight experts in the layer and a router that sends each token to two of them. The other six do not run for that token.

The context length is a third knob. It is how many tokens are in the window attention can see. It is not the parameter count, and it is not how many experts you have.

## Three moves

1. **Dense.** Every token pays for every parameter in the layer. Capacity and cost move together.
2. **Sparse.** A router picks a few experts. Switch Transformer (Fedus et al., 2021) sends each token to one expert. Mixtral sends each token to two. You can have a large total of parameters and a smaller cost per token. The router is now part of the model you have to get right.
3. **Window.** In the original transformer, self-attention compares every token with every other token, so the work grows with the square of the length. A longer window is a compute and memory choice. Later designs change the comparison. They do not make the length free.

!!! warning "Where it breaks"

    A larger window does not mean the model uses every token equally well. A sparse model can be large on paper and still route a token to the wrong expert.

    Comparing "7 billion" with "8×7 billion" as if both numbers were the cost per token mixes a dense count with a sparse one.

!!! example "Your turn"

    A dense layer uses 8 units of work per token. A router runs 2 of 8 experts, and the router itself is cheap enough to ignore for this exercise.

!!! question "Check yourself"

    How much of the dense work does that token do?

??? success "Answers"

    About 2 of the 8, so about a quarter, if the experts are the same size and you ignore the router. The other experts are parameters you stored and did not run for that token.

## Go further

- [Fedus et al., Switch Transformers](https://arxiv.org/abs/2101.03961)
- [Jiang et al., Mixtral of Experts](https://arxiv.org/abs/2401.04088)
- [Attention and the transformer](attention-and-the-transformer.md)
