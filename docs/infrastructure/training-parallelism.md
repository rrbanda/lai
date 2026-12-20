---
title: "Training parallelism"
description: "Parallelism chooses which tensor is split. The split chooses the message."
---

!!! abstract "You can explain"

    Parallelism chooses which tensor is split. The split chooses the message.

## See it

Eight GPUs, one fast domain, one layer that does not fit on one GPU.

Tensor parallelism splits that layer's matrix across the eight. Every step, they exchange partial results. Data parallelism instead copies the whole model and gives each GPU different samples. The exchange is then the gradients, after the step, not a message inside the layer. Same eight GPUs. A different tensor is split, so a different message moves, at a different time.

Narayanan et al. describe data, tensor, and pipeline parallelism as the three cuts used to train a large model on a cluster. NCCL is the library that runs the collective. Its user guide documents AllReduce, AllGather, and ReduceScatter. An all-to-all is the same library's tool when tokens have to change GPUs, as they do for experts.

## Three moves

1. **Split the data.** Each GPU holds the model and different samples, then a sum of gradients lands on every GPU. Fully sharded data parallel ([Zhao et al.](https://arxiv.org/abs/2304.11277)) keeps that pattern and also shards the parameters, the gradients, and the optimizer state, gathering a layer when it is needed. The copy is no longer fully resident.
2. **Split the step.** Tensor parallelism splits a layer's multiply. Expert parallelism puts different experts on different GPUs, and the router's tokens move with an all-to-all. Both talk during the step, so they want the fast domain from the scale-up page. At inference, spreading experts across many GPUs is the same split, sometimes called wide expert parallelism. The message is still the all-to-all.
3. **Split the depth or the sequence.** Pipeline parallelism puts early layers on one GPU and later layers on another. Activations move forward and gradients move back. A stage with nothing to run is a bubble. Several micro-batches hide part of it. Context parallelism splits the sequence so the cache is shared. [Ring attention](https://arxiv.org/abs/2310.01889) (Liu et al.) is one way to do that look-back without putting the whole sequence on one GPU.

!!! warning "Where it breaks"

    Tensor parallelism across a slow network makes every layer wait. The step time becomes the network time. Pipeline parallelism that is mostly bubble is GPUs you are paying to stand still.

    NCCL is the wrong name for moving a KV cache between inference workers. That transfer is the disaggregation page. A collective and a point-to-point cache move are different operations.

!!! example "Your turn"

    The model fits on the eight GPUs inside one NVLink domain and does not fit on one. A second plan runs the same tensor parallel across eight GPUs that only share the cluster network.

!!! question "Check yourself"

    Which plan keeps the per-layer collective on the fast side of the boundary?

??? success "Answers"

    The eight GPUs that share NVLink. The other plan pays the collective on the slow network, on every layer. If the model still does not fit inside the domain, add pipeline or sharding for the rest, and measure the bubble and the gather. Do not widen tensor parallel past the domain to avoid that measurement.

## Go further

- [Narayanan et al., Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)
- [NVIDIA NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html)
- [Scale-up and scale-out](../hardware/scale-up-and-scale-out.md)
