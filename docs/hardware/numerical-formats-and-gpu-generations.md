---
title: "Numerical formats and GPU generations"
description: "A new generation changes the bits you can store and the memory you can fill. The name is not the speed."
---

!!! abstract "You can explain"

    A new generation changes the bits you can store and the memory you can fill. The name is not the speed.

## See it

NVIDIA's [H100 SXM table](https://www.nvidia.com/en-us/data-center/h100/) lists 80 GB of HBM3 at 3.35 TB/s. The [H200 table](https://www.nvidia.com/en-us/data-center/h200/) lists 141 GB of HBM3e at 4.8 TB/s. Both SXM tables list FP8 tensor cores at 3,958 teraFLOPS with sparsity. The H200 page marks its specifications preliminary.

Same advertised FP8 line, more room, more bandwidth. For a decode step that is waiting on bytes, that is the advantage. A higher peak on a different line would be a different claim.

Take the 7 billion parameters from the memory page, at 2 bytes each: 14 GB of weights, using 10⁹ bytes to the gigabyte. Leftover on the 80 GB table is 66 GB. Leftover on the 141 GB table is 127 GB. Both leftovers are before the runtime. The larger one is where a longer cache can live.

## Three moves

1. **Read the line that matches the phase.** Capacity is whether the weights and the cache fit. Bandwidth is how fast a memory-bound step moves. A tensor-core FLOP number is the arithmetic peak, often printed with sparsity. Decode often hits bandwidth first. The roofline on the memory page is that picture.
2. **Precision arrived with the generation.** The [A100 table](https://www.nvidia.com/en-us/data-center/a100/) lists TF32, FP16, and BF16 tensor cores, and multi-instance GPU, up to seven instances on the 80 GB card. It does not list FP8. Hopper's H100 table does. NVIDIA's [GB200 NVL72 page](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) calls the next step a second-generation Transformer Engine and attributes FP4 to it. Fewer bits move less and fit more. The quality check is still the quantisation page.
3. **Date the spec.** The reference-architecture table lists B200 SXM at 180 GB of HBM3e and up to 8 TB/s. That is a different card from the H200, not a software setting. Rubin, in NVIDIA's [5 January 2026 note](https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer), is the generation after Blackwell: a Vera CPU, a Rubin GPU, and a sixth-generation NVLink. Read it as a dated product note.

!!! warning "Where it breaks"

    Quoting the sparse FP8 peak as the speed of decode. Sparsity is a property of that peak. A step that does not hit it does not get it.

    An 80 GB card and a 141 GB card with the same FP8 line are not the same machine once the cache does not fit. They are also not different machines if your working set already fit and the step was compute-bound.

!!! example "Your turn"

    Weights are 14 GB. You are choosing between the H100 SXM table and the H200 table above. Ignore the runtime for this exercise.

!!! question "Check yourself"

    How much room is left for the cache on each, and which advertised number did not change?

??? success "Answers"

    80 minus 14 is 66 GB. 141 minus 14 is 127 GB. Both are before the runtime. The FP8 tensor-core line cited here, 3,958 teraFLOPS with sparsity, is the number that did not change. Bandwidth did: 3.35 TB/s versus 4.8 TB/s, on those tables. The H200 page still says preliminary.

## Go further

- [NVIDIA, HGX H100, H200, and B200 components](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components)
- [GPUs and memory math](gpus-and-memory-math.md)
