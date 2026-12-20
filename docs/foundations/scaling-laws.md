---
title: "Scaling laws"
description: "Loss falls in a smooth way as you add data, parameters, and compute, until something else runs out."
---

!!! abstract "You can explain"

    Loss falls in a smooth way as you add data, parameters, and compute, until something else runs out.

## See it

Kaplan et al. (2020) trained language models across a wide range of sizes and found that the loss fell as a power law in parameter count, dataset size, and compute, inside the range they measured. A power law is a smooth curve on a log-log plot, not a promise that the next jump will look like the last one.

Hoffmann et al. (2022), the Chinchilla paper, then asked a different question: for a fixed compute budget, how should you split it between model size and number of training tokens? Their answer was to scale the two together. Several large models of that period had been trained on too little data for their size.

## Three moves

1. **A measured range.** A scaling law is a fit to runs you did. Outside that range it is an extrapolation.
2. **Three knobs.** Parameters, tokens, and the compute you spend are related, and they are not the same knob. A bigger model trained on too few tokens can lose to a smaller model trained on more.
3. **What "runs out" means.** The fit breaks when the data is repeated into uselessness, when the loss you measure is not the loss you care about, or when a change of architecture moves you off the curve you fitted.

!!! warning "Where it breaks"

    A lower training loss is not a higher score on your task. The law is about the loss they plotted.

    Chinchilla revised how to spend a budget. It did not say that every larger model is better. A model past the data you have is a guess.

!!! example "Your turn"

    You can afford one training run. Option A doubles the parameters and keeps the token count. Option B keeps the parameters and doubles the tokens. You do not yet know which is compute-optimal.

!!! question "Check yourself"

    What single comparison would tell you?

??? success "Answers"

    Train both at the compute you can actually spend, and compare the held-out loss. The scaling papers are fits to that kind of comparison. One of the two options is not automatically the right spend.

## Go further

- [Kaplan et al., Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)
- [Hoffmann et al., Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)
- [Dense models, mixture-of-experts, and context length](dense-models-mixture-of-experts-and-context-length.md)
