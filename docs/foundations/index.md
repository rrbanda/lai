---
title: Foundations
description: "The ideas underneath a model call: numbers, training, and the transformer."
---

The ideas underneath a model call: numbers, training, and the transformer.

- [A neuron, a loss, and gradient descent](neuron.md) — A neuron is a weighted sum and a bend. Training pushes that sum toward a number you chose.
- [Vectors, matrices, and embeddings](vectors-matrices-and-embeddings.md) — An embedding is a list of numbers. Similar things point in similar directions.
- [Distributions and uncertainty](distributions-and-uncertainty.md) — A model’s answer sits in a spread, and the spread is part of the answer.
- [Generalisation and overfitting](generalisation-and-overfitting.md) — A model can memorise the examples and still be wrong on the next one.
- [Tokens](tokens.md) — The model does not see words. It sees pieces of text you can count.
- [Attention and the transformer](attention-and-the-transformer.md) — Attention lets each piece of text look at the others before the next piece is chosen.
- [Grouped-query and latent attention](grouped-query-and-latent-attention.md) — The cache stores keys and values. Sharing them, or compressing them, is how the cache shrinks.
- [Dense models, mixture-of-experts, and context length](dense-models-mixture-of-experts-and-context-length.md) — Size, sparsity, and how much text fits are three different choices.
- [State-space models](state-space-models.md) — A state-space layer keeps a running state. It does not look back at every earlier token.
- [Scaling laws](scaling-laws.md) — Loss falls in a smooth way as you add data, parameters, and compute, until something else runs out.
- [From pretraining to an assistant](from-pretraining-to-an-assistant.md) — Pretraining makes a text continuer. Later training teaches it to follow an instruction.
- [Prompting, retrieval, or fine-tuning](prompting-retrieval-or-fine-tuning.md) — Three ways to change what a model does, and they are not interchangeable.
- [Distillation and synthetic data](distillation-and-synthetic-data.md) — A smaller model can be taught from a larger model’s answers, and those answers can be wrong together.
- [Reasoning models and test-time compute](reasoning-models-and-test-time-compute.md) — Some models spend extra tokens thinking. That spend is a cost you choose.
- [Verifiers and faithful reasoning](verifiers-and-faithful-reasoning.md) — A checker can score the answer. The written reasoning is not always the reason.
