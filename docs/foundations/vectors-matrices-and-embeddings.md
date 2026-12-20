---
title: "Vectors, matrices, and embeddings"
description: "An embedding is a list of numbers. Similar things point in similar directions."
---

!!! abstract "You can explain"

    An embedding is a list of numbers. Similar things point in similar directions.

## See it

These numbers are a toy, not the output of a trained model.

`cat` is `[0.9, 0.1]`. `dog` is `[0.8, 0.2]`. `car` is `[0.1, 0.9]`.

The dot product of `cat` and `dog` is `0.9×0.8 + 0.1×0.2 = 0.74`. The dot product of `cat` and `car` is `0.9×0.1 + 0.1×0.9 = 0.18`.

Cosine similarity divides by the lengths, so it compares direction. Here `cat` and `dog` land near 0.99. `cat` and `car` land near 0.22. Closer in direction means "more alike" only for whatever the training task treated as alike.

## Three moves

1. **Vector.** An ordered list of numbers. Adding two vectors adds each position. Multiplying by a scalar stretches the list.
2. **Matrix.** A grid that maps one vector to another. A layer of a network is this map, then a bend.
3. **Embedding.** A vector trained so items that show up in similar contexts point in similar directions. Word2vec (Mikolov et al., 2013) trains that by predicting nearby words.

!!! warning "Where it breaks"

    Near in the space is not "means the same thing." Words that appear in the same contexts, including some opposites, can sit close together.

    A direction in a toy diagram is not a fact you can quote. The coordinates depend on the training data and the training run.

!!! example "Your turn"

    Take `cat · dog = 0.74` from above. Change `dog` to `[0.1, 0.2]` and recompute the dot product. It falls to `0.9×0.1 + 0.1×0.2 = 0.11`. One edited coordinate is enough to move a neighbour.

!!! question "Check yourself"

    Why can two words with opposite meanings still have similar embeddings?

??? success "Answers"

    The usual training task is "which words appear nearby," not "which words are synonyms." Opposites often share a context, so the vectors can point the same way.

## Go further

- [Mikolov et al., Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781)
- [Grant Sanderson, Vectors, chapter 1 of Essence of Linear Algebra](https://www.youtube.com/watch?v=fNk_zzaMoSs)
- [word2vec](https://github.com/tmikolov/word2vec)
- [A neuron, a loss, and gradient descent](neuron.md)
