---
title: "Grouped-query and latent attention"
description: "The cache stores keys and values. Sharing them, or compressing them, is how the cache shrinks."
---

!!! abstract "You can explain"

    The cache stores keys and values. Sharing them, or compressing them, is how the cache shrinks.

## See it

Multi-head attention gives every query head its own keys and values. Eight query heads means eight key heads and eight value heads. The cache holds all of them.

Multi-query attention ([Shazeer, 2019](https://arxiv.org/abs/1911.02150)) keeps the eight query heads and stores one key head and one value head, shared by all of them. Grouped-query attention (Ainslie et al., 2023) sits between the two. Two groups means two key heads and two value heads. The cache is eight, two, or one, if the head size stays the same. That ratio is a count of heads, not a measured quality score.

Multi-head latent attention, introduced in the [DeepSeek-V2 paper](https://arxiv.org/abs/2405.04434), does not share heads. It stores a shorter vector and expands it into keys and values when they are needed. The extra multiply is the price of the smaller cache. Their paper compares this with grouped-query attention on their models. That comparison is theirs, not a result about every model.

## Three moves

1. **Count the KV heads.** Multi-head stores one key and value per query head. Multi-query stores one pair for the layer. Grouped-query stores one pair per group. The cache scales with that count.
2. **Expect a quality trade.** Ainslie et al. present grouped-query as the interpolation: fewer groups are closer to multi-query, and as many groups as query heads is multi-head again. Fewer heads is not free accuracy. Measure the task.
3. **Do not confuse compression with sharing.** Latent attention still has many heads. What shrinks is the vector you keep. Serving it is a different kernel than serving grouped-query, because the expand step is part of the layer.

!!! warning "Where it breaks"

    A smaller cache does not make the weights smaller. Quantisation is the other page. A model can use grouped-query and 4-bit weights, and those are two different savings.

    Copying a head-count from a paper onto a different model does not copy their loss. The DeepSeek-V2 comparison is about the models they trained.

!!! example "Your turn"

    A layer has 8 query heads. You move from multi-head attention to grouped-query with 2 groups. Head size stays the same.

!!! question "Check yourself"

    What fraction of the multi-head KV cache does that layer store?

??? success "Answers"

    Two of the eight key heads, and two of the eight value heads, so about a quarter of that layer's KV cache. The query heads did not shrink. The weights of the rest of the model did not shrink either.

## Go further

- [Ainslie et al., GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- [Attention and the transformer](attention-and-the-transformer.md)
