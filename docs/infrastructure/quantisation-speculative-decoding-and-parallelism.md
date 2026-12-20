---
title: "Quantisation, speculative decoding, and parallelism"
description: "You can shrink the weights, guess ahead, or split the model across chips."
---

!!! abstract "You can explain"

    You can shrink the weights, guess ahead, or split the model across chips.

## See it

A model with 7 billion parameters, stored at 16-bit floats, needs 2 bytes each. That is 14 billion bytes, 14 gigabytes if a gigabyte is 10⁹, for the weights alone. At 8 bits the weights are 7 gigabytes. At 4 bits they are 3.5. The KV cache and the activations are extra. They do not shrink just because you counted the weights.

Those are three different ways to go faster, and they do not do the same job.

## Three moves

1. **Quantise.** Store numbers in fewer bits. The multiply gets cheaper and the weights move faster. The distribution you sample from has changed. Some tasks lose more than others. Measure the task, not the bit width.
2. **Speculate.** Leviathan et al. (2022) have a small draft model propose several tokens, and the large model check them in one pass. Accepted tokens are a saving. A rejected draft is work you discard. The output distribution can be kept the same as the large model's. Speed is not free accuracy unless the method says so. Theirs is designed to match the target distribution.
3. **Split.** Data parallel copies the model and splits the requests. Tensor parallel splits a layer across chips and needs them to talk on every step. Pipeline parallel splits layers into stages and moves activations between stages. The first adds capacity for more requests. The other two are how one model fits, and they add communication. Which message moves, and on which fabric, is the [training parallelism](training-parallelism.md) page. The same three names show up at inference when one copy of the model does not fit.

!!! warning "Where it breaks"

    A 4-bit model is not the 16-bit model with a smaller bill. Run the evaluation you care about before you call them the same.

    Speculative decoding slows you down when the draft is usually wrong. Parallelism across chips is slower than one chip when the chips spend the step waiting on each other.

!!! example "Your turn"

    The weights at 16 bits do not fit in 10 gigabytes. The 4-bit copy does. Your evaluation score drops on the task you sell.

!!! question "Check yourself"

    Which problem did quantisation solve, and which did it open?

??? success "Answers"

    It solved the fit. It opened a quality gap. The 16-bit model that does not fit is not a shippable alternative until you split it or buy memory. The 4-bit model is not a shippable alternative until the score is one you accept.

## Go further

- [Leviathan et al., Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [Serving a model and measuring it](serving-a-model-and-measuring-it.md)
