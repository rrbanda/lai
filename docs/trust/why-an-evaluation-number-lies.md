---
title: "Why an evaluation number lies"
description: "A score can look strong because the test saw the future, the answer, or the same example twice."
---

!!! abstract "You can explain"

    A score can look strong because the test saw the future, the answer, or the same example twice.

## See it

You hold out question 12. The model scores well. Then you notice question 12 was in the training corpus, word for word. The score measured memory of that item, not performance on a new one.

Golchin and Surdeanu studied this as contamination: a benchmark item that was already in the training data. A high number on a contaminated item does not transfer to the next item, which the model has not seen.

Two other ways the number lies, with no contamination at all. The prompt includes the answer. Or you tune the prompt on the test set, then report the test set. The set stopped being a test when it started choosing the system.

## Three moves

1. **A wall between train and test.** If an item can influence weights, prompts, or retrievers before you score it, it is not a test.
2. **A wall around the answer.** The grader may see the answer. The system being graded may not, unless the task is to use a source you handed it on purpose.
3. **A second look.** When a number is surprising, check for overlap with the training data, with the prompt, and with the examples you used while debugging.

!!! warning "Where it breaks"

    A public benchmark is the most likely place to find overlap, because the web is full of copies of it.

    A clean number on an easy set still says nothing about a harder set. Report the set you meant, not a cousin of it.

!!! example "Your turn"

    While debugging, you add question 12 to the prompt as an example, then leave it in the scored run.

!!! question "Check yourself"

    What does the score on question 12 measure?

??? success "Answers"

    It measures whether the system can copy an answer that was in the prompt. Remove question 12 from the prompt and score it again if you want a test.

## Go further

- [Golchin and Surdeanu, Time Travel in LLMs: Tracing Data Contamination in Large Language Models](https://arxiv.org/abs/2308.08493)
- [Knowledge graphs and entity resolution](../tools/knowledge-graphs-and-entity-resolution.md)
