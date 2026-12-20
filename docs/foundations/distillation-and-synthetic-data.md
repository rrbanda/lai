---
title: "Distillation and synthetic data"
description: "A smaller model can be taught from a larger model’s answers, and those answers can be wrong together."
---

!!! abstract "You can explain"

    A smaller model can be taught from a larger model’s answers, and those answers can be wrong together.

## See it

A large model gives a question a soft answer: 0.7 on the right class, 0.2 on a near miss, 0.1 on the rest. A hard label would have been a single 1.

Hinton et al. (2015) train the small model to match that soft distribution. The near miss is information. The hard label throws it away. This is distillation. The small model is the student. The large model is the teacher.

Synthetic data is the related trap. The student's training text is text the teacher wrote. If the teacher is wrong in the same way on a whole slice of questions, the student learns that slice wrong, together.

## Three moves

1. **Soft targets.** Distillation matches the teacher's probabilities, often at a raised temperature so the small probabilities are visible.
2. **A smaller student.** You pay the teacher's cost once, then serve the student. You inherit the teacher's mistakes on the prompts you distilled.
3. **A closed loop.** Shumailov et al. showed that if successive models are trained on data produced by earlier models, without enough fresh real data, the tails of the distribution are lost. They called this model collapse. Mixing real data back in changes the result. The failure is the closed loop, not the existence of a teacher.

!!! warning "Where it breaks"

    A student cannot know which of the teacher's answers were wrong unless something outside the teacher says so.

    A benchmark written by the same model family is a soft target pointed at itself.

!!! example "Your turn"

    You have 100 teacher answers and no human labels.

!!! question "Check yourself"

    Name the one extra artefact that would let you refuse a bad student, and say why the 100 answers are not that artefact.

??? success "Answers"

    A set of answers you trust that the teacher did not write: a held-out human label, a unit test, or a measurement. The teacher's answers are the training signal. They cannot also be the check.

## Go further

- [Hinton et al., Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)
- [Shumailov et al., The Curse of Recursion](https://arxiv.org/abs/2305.17493)
- [Prompting, retrieval, or fine-tuning](prompting-retrieval-or-fine-tuning.md)
