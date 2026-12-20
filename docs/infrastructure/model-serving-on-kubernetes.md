---
title: "Model serving on Kubernetes"
description: "The cluster schedules the model onto machines that have the right chips."
---

!!! abstract "You can explain"

    The cluster schedules the model onto machines that have the right chips.

## See it

A pod asks for `nvidia.com/gpu: 1`. The scheduler places it on a node that has that resource free. A pod that does not ask lands on any node with CPU and memory, and then the process finds no device.

Kubernetes documents this as extended resource scheduling. The device plugin on the node is what makes the count true. A label you typed on the node, and a request the pod forgot, are not the same mechanism.

The weights still have to fit, from the previous page. The scheduler does not add 14 gigabytes. It only refuses a pod when the requested count of devices is unavailable.

## Three moves

1. **Request the device.** The pod spec says how many GPUs. The scheduler treats that as a resource. A missing request is a CPU pod.
2. **Fit the memory.** Set the model and the cache so they fit the card on that node. Nodes in one pool should be the same card, or you will schedule a large model onto a small one.
3. **Spread the failures.** More than one replica, on more than one node, if a dead node should not be an outage. A single pod is a single failure.

!!! warning "Where it breaks"

    Two pods that each request one GPU will not share a card just because the model would have fit beside the other in memory. The request is in whole devices unless you have set up sharing on purpose.

    A node selector that says "gpu" in a label, and a request that does not mention the device, will still schedule onto a node and fail at runtime.

!!! example "Your turn"

    The pod starts, the log says no CUDA device, and the node is full of cards.

!!! question "Check yourself"

    What did the pod fail to ask for?

??? success "Answers"

    The GPU resource. The scheduler was satisfied with CPU and memory. Add the device request, and confirm the pod lands on a node whose device plugin advertises one.

## Go further

- [Kubernetes, Schedule GPUs](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/)
- [GPUs and memory math](../hardware/gpus-and-memory-math.md)
