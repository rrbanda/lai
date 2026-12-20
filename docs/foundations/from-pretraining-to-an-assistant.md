---
title: "From pretraining to an assistant"
description: "Pretraining makes a text continuer. Later training teaches it to follow an instruction."
---

!!! abstract "You can explain"

    Pretraining makes a text continuer. Later training teaches it to follow an instruction.

## See it

Give a pretrained model the prefix `The capital of France is`. Its job is to continue the text. Ask an instruction-tuned model `What is the capital of France?` and its job is to answer.

The second behaviour is trained. InstructGPT (Ouyang et al., 2022) did it in three steps: supervised fine-tuning on demonstrations of the desired behaviour, a reward model trained on human comparisons, and reinforcement learning from that reward model.

Later methods, such as direct preference optimisation, skip an explicit reward model. The split remains: pretraining predicts the next token on a corpus; a later stage teaches the shape of an answer.

## Three moves

1. **Pretraining.** Next-token prediction on a large corpus. The model becomes a continuer. Facts that were in the corpus can be in the weights. So can accidents of the corpus.
2. **Demonstrations.** Supervised fine-tuning on instruction and response pairs makes the continuation look like an answer.
3. **Preferences.** A further stage ranks answers. InstructGPT used a reward model and a reinforcement-learning update. The point of the stage is to prefer some answers over others, not to reread the pretraining corpus.

!!! warning "Where it breaks"

    Instruction tuning does not add a library. A fact that was absent, or wrong, in pretraining is still absent unless you bring it in another way.

    The preference stage optimises the comparisons you collected. If those comparisons reward a fluent wrong answer, that is what you get more of.

!!! example "Your turn"

    Write one pretraining prefix and one instruction for the same fact. The prefix should be a sentence to continue. The instruction should be a question. Notice that only the second one tells the model that it is supposed to stop and answer.

!!! question "Check yourself"

    What does the preference stage change, and what does it leave in place?

??? success "Answers"

    It changes which kinds of answers win. It does not, by itself, put a new dated fact into the weights. The model is still a next-token predictor underneath the new objective.

## Go further

- [Ouyang et al., Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155)
- [Scaling laws](scaling-laws.md)
