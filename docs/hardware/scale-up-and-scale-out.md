---
title: "Scale-up and scale-out"
description: "Scale-up is the fast fabric between GPUs. Scale-out is the network between those domains."
---

!!! abstract "You can explain"

    Scale-up is the fast fabric between GPUs. Scale-out is the network between those domains.

## See it

NVIDIA's tuning guide for GB200 NVL72 draws the boundary. Before that rack, the NVLink domain they compare was eight GPUs on an HGX H200 baseboard, at 900 GB/s per GPU. NVL72 puts 72 Blackwell GPUs in one NVLink domain, with fifth-generation NVLink at 1.8 TB/s per GPU. Those are NVIDIA's figures for that comparison.

NVLink is the link. NVSwitch is the switch that connects the GPUs in the domain, so it is not a cable between one pair. Past the domain, a cluster network takes over. InfiniBand is the usual high-performance fabric. [Spectrum-X](https://www.nvidia.com/en-us/networking/spectrumx/) is NVIDIA's Ethernet for the same kind of traffic. [GPUDirect RDMA](https://developer.nvidia.com/gpudirect) lets a network device move bytes to and from GPU memory without staging them through the host.

The rack did not abolish scale-out. A job bigger than 72 GPUs still crosses a network. Rubin's [January 2026 note](https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer) states sixth-generation NVLink at 3.6 TB/s per GPU. The [16 March 2026 note](https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform) states a Vera Rubin NVL72 rack of 72 Rubin GPUs and 36 Vera CPUs. Those are NVIDIA's figures on those dates. The boundary moves. It does not disappear.

## Three moves

1. **Name the domain.** The GPUs that share NVLink are where a collective inside a layer is cheap. Tensor parallelism wants to live there.
2. **Name the crossing.** A collective that leaves the domain waits on the slower fabric. Sixteen-way tensor parallel on an eight-GPU domain means eight of the shards are outside.
3. **Read an idle GPU in three ways.** High bandwidth and low arithmetic is the memory-bound decode from the memory page. High arithmetic is a compute-bound prefill. Both low usually means the chip is waiting on a peer, the host, or the network, not that the model is small.

!!! warning "Where it breaks"

    Treating Ethernet as always the wrong side of the choice. A fabric that delivers the collective on time is the right fabric. Measure the step. Do not choose the brand and skip the measurement.

    Treating NVLink as infinite. Seventy-two GPUs still have a hop, and a domain of eight still fills up.

!!! example "Your turn"

    The fast domain is 8 GPUs. The model is split tensor-parallel across 16.

!!! question "Check yourself"

    What does every layer wait on that it would not wait on inside the domain?

??? success "Answers"

    The eight shards that sit outside the NVLink domain. Every layer's collective crosses the slower network. Cut tensor parallel to the domain, and use another split for the rest. Then measure. A second kind of parallelism can be cheaper than a collective on the wrong fabric.

## Go further

- [NVIDIA, GB200 NVL72 multi-node tuning guide](https://docs.nvidia.com/multi-node-nvlink-systems/multi-node-tuning-guide/overview.html)
- [Numerical formats and GPU generations](numerical-formats-and-gpu-generations.md)
