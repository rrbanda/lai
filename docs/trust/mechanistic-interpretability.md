---
title: "Mechanistic interpretability"
description: "Some internal features can be found and named. Most of the network stays mixed together."
---

!!! abstract "You can explain"

    Some internal features can be found and named. Most of the network stays mixed together.

## See it

You would like one neuron to mean one thing, so you could read the network the way you read a variable name. Elhage et al. (2022), in a toy model, show why that fails when the model has more features than neurons. The features overlap. One neuron participates in several. They call the overlap superposition.

A feature can still be found. Sparse methods look for directions that are active on few inputs and that you can name. Finding a direction is not the same as having a complete diagram of the model. The toy result is that the diagram will not be "one neuron, one concept" once there are more concepts than neurons.

## Three moves

1. **A feature is a direction, not a neuron.** Look for a pattern that is on for some inputs and off for others, and that you can affect.
2. **Superposition is the packing.** When features share neurons, ablating one neuron damages several features. You have not found "the neuron for the thing."
3. **A name is a hypothesis.** You check it by turning the direction up or down and seeing the behaviour change in the way the name predicts. A label with no intervention is a caption.

!!! warning "Where it breaks"

    A pretty feature on a toy, or on one prompt, is not a guarantee about the next prompt. Publish the intervention, not only the picture.

    Most of the computation is not a feature you have named. Treat an explanation from interpretability as a partial map. The unnamed part still runs.

!!! example "Your turn"

    You delete one neuron and five behaviours change.

!!! question "Check yourself"

    What does superposition say you did not find?

??? success "Answers"

    A single concept. The neuron was carrying more than one feature. The deletion is real. The story "this neuron is the concept" is not.

## Go further

- [Elhage et al., Toy Models of Superposition](https://transformer-circuits.pub/2022/toy_model/index.html)
- [Multi-tenant agent sandboxes](multi-tenant-agent-sandboxes.md)
