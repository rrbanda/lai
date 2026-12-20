---
title: "Context windows and context rot"
description: "The window is finite, and filling it can make the model worse at using what is there."
---

!!! abstract "You can explain"

    The window is finite, and filling it can make the model worse at using what is there.

## See it

The window is the tokens the model can see on this call. A 100,000-token window does not mean the 100,000th token is used as carefully as the 10th.

Liu et al. (2023) measured this on multi-document questions. Accuracy was highest when the relevant document was at the start or the end of the context, and lower when it sat in the middle. They called the pattern "lost in the middle."

Anthropic's context-engineering note gives the architectural reason they use: self-attention forms a comparison for each pair of tokens, so the comparisons grow with the square of the length, and the attention budget gets thinner as the window fills.

## Three moves

1. **A hard cap.** Past the window, tokens are not in the call. Truncating the start and truncating the end delete different things.
2. **Position matters.** On the tasks Liu et al. measured, the middle was the weak spot. Do not assume your model has the same curve. Do measure it.
3. **Filling has a cost.** Adding a document that is merely related spends window and can pull attention off the document that matters.

!!! warning "Where it breaks"

    "It fits" is not "it will use it." A test that only checks short prompts will not show the drop.

    The lost-in-the-middle curve is a measured result on the models and tasks in that paper. A newer model can move the curve. It does not remove the need to measure.

!!! example "Your turn"

    You have a question and one relevant page. You also have twenty unrelated pages that fit in the window.

!!! question "Check yourself"

    What do you send, and what do you hold back?

??? success "Answers"

    Send the question and the relevant page. Hold the twenty back. They fit, and they are how a middle gets built out of noise.

## Go further

- [Liu et al., Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- [Chains, versions, and prompt caching](chains-versions-and-prompt-caching.md)
