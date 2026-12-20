---
title: "Attention and the transformer"
description: "Attention lets each piece of text look at the others before the next piece is chosen."
---

!!! abstract "You can explain"

    Attention lets each piece of text look at the others before the next piece is chosen.

## See it

A toy, with made-up vectors. The piece `it` has query `[1, 0]`. The earlier piece `animal` has key `[1, 0]`. The piece `street` has key `[0, 1]`.

The score is the dot product. `it` scores 1 against `animal` and 0 against `street`.

Softmax turns that into weights. `e¹ / (e¹ + e⁰)` is about 0.73, and the rest, about 0.27, goes to `street`. The value `it` reads is mostly the value stored at `animal`.

That is attention: a weighted look at other positions. The weights depend on the content, not on a fixed window.

## Three moves

1. **Query, key, value.** Each token is mapped to three vectors. The query is what this position is looking for. The key is what it offers. The value is what it passes on.
2. **Weights.** Scores are dot products, scaled down by the square root of the key dimension so the softmax does not saturate. Softmax makes the weights positive and summing to 1.
3. **A stack.** The transformer (Vaswani et al., 2017) repeats attention and a small feed-forward network, with residual connections. Position is added because attention by itself has no order. The original model also masks the future, so a left-to-right language model cannot look ahead.

!!! warning "Where it breaks"

    In the original transformer, every token is compared with every other token in the window. The comparisons grow with the square of the length. A longer window is more work, not a free memory.

    A high attention weight is not an explanation you can trust. It is a mixing weight inside one layer.

!!! example "Your turn"

    Keep the keys above. Change the query from `[1, 0]` to `[0, 1]`.

!!! question "Check yourself"

    The scores swap. Which piece now gets about 0.73 of the weight?

??? success "Answers"

    `street`. The query now matches that key. Nothing else in the toy changed.

## Go further

- [Vaswani et al., Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Grant Sanderson, Attention in transformers, visually explained](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- [The Annotated Transformer](https://github.com/harvardnlp/annotated-transformer)
- [Tokens](tokens.md)
