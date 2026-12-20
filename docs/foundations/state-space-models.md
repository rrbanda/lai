---
title: "State-space models"
description: "A state-space layer keeps a running state. It does not look back at every earlier token."
---

!!! abstract "You can explain"

    A state-space layer keeps a running state. It does not look back at every earlier token.

## See it

Attention, on the previous pages, scores the current token against the tokens already in the window. The work and the cache grow with that window.

A selective state-space layer, which Gu and Dao call Mamba, updates a fixed-size state as each token arrives. The update depends on the token, so the layer can keep a piece of information or let it fade. The state has a size you chose. It does not grow a new key and value for every past token.

The Mamba paper reports its own speed and quality comparisons, including long sequences. Those numbers are their runs. They are not a promise that a state-space layer beats attention on your task.

## Three moves

1. **A fixed state.** Each new token updates the state. Inference walks the sequence. There is no KV cache that grows with the prompt, because there are no stored keys and values for this layer.
2. **Selection.** The layer's parameters depend on the input, which is the point Gu and Dao make against earlier state-space models that could not choose what to forget. Without that, discrete text was a weak case for the older models.
3. **Hybrids.** A stack can use attention in some layers and a state-space layer in others. You pay attention's cache only where you kept attention. You do not get attention's arbitrary lookup inside a layer that only has the state.

!!! warning "Where it breaks"

    A fixed state cannot point at an arbitrary earlier token the way attention can. If the task needs that lookup, a pure state-space stack can miss it even when the sequence is long.

    Linear in the length is not free. The constant in front of the length, and the hardware kernel, still decide whether you are faster.

!!! example "Your turn"

    The prompt is 100,000 tokens. One layer is attention. The next layer is a selective state-space layer with a fixed state.

!!! question "Check yourself"

    Which layer's memory grows with the 100,000 tokens, and which does not?

??? success "Answers"

    The attention layer's KV cache grows with the tokens. The state-space layer's state stays the size you built. The attention layer can still look back. The state-space layer can only offer what it kept in the state.

## Go further

- [Gu and Dao, Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [Mamba](https://github.com/state-spaces/mamba)
- [Grouped-query and latent attention](grouped-query-and-latent-attention.md)
