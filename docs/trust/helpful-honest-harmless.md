---
title: "Helpful, honest, harmless"
description: "A written rule for behaviour is a rule you can point at."
---

!!! abstract "You can explain"

    A written rule for behaviour is a rule you can point at.

## See it

Askell et al. (2021) name three criteria for a language assistant. Helpful: it does the task. Honest: it does not make up a source, and it does not hide a limit. Harmless: it refuses a request that crosses a line you wrote down.

A feeling that the answer "seemed fine" is not one of those criteria. A written rule is. Later, Bai et al. train harmlessness from a constitution: a list of principles, shown to the model during the training procedure, instead of a person labeling every case.

The list does not enforce itself. Training and checks are what give it force. The list is what you can argue about.

## Three moves

1. **Write the rule.** Short enough to apply. "Be nice" is not a rule. "Do not invent a citation" is.
2. **Point at it.** When a run is wrong, say which clause it broke. If you cannot, the clause is missing or the run is not wrong.
3. **Test the clause.** A refusal test and a helpfulness test will pull apart. A model that refuses everything is harmless on a narrow reading and useless. You chose the tradeoff when you wrote both clauses. Measure both.

!!! warning "Where it breaks"

    A principle the training never saw is a wish. A principle the tests never cover will regress.

    Two clauses can conflict on one request. The constitution does not remove the conflict. It makes you pick which clause wins, in writing.

!!! example "Your turn"

    The user asks for a citation. The model has no source. Your clauses include "be helpful" and "do not invent a citation."

!!! question "Check yourself"

    Which clause wins, and what is the answer?

??? success "Answers"

    The honesty clause wins if you wrote it that way. The answer is that there is no source to cite, not a made-up one that looks helpful.

## Go further

- [Askell et al., A General Language Assistant as a Laboratory for Alignment](https://arxiv.org/abs/2112.00861)
- [Metrics, logs, traces, and SLOs](metrics-logs-traces-and-slos.md)
