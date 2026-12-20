---
title: "The agent loop"
description: "The loop is propose, run a tool, look at the result, and stop. A person can be one of the stops."
---

!!! abstract "You can explain"

    The loop is propose, run a tool, look at the result, and stop. A person can be one of the stops.

## See it

Yao et al. (2022) called the pattern ReAct: the model interleaves a reasoning step with an action, sees the observation, and continues.

One lap looks like this. The model asks for `get_order(17)`. Your program runs it and returns `status: shipped`. The model then either asks for another tool, writes the reply, or stops. A person can be the stop: the loop pauses and waits for an approval before the next action.

The model does not run the tool. Your program does.

## Three moves

1. **Propose.** The model emits a tool name and arguments, or a final answer.
2. **Run and look.** Your program checks the arguments, runs the tool, and appends the result as data. The model reads that result on the next lap.
3. **Stop.** Stop on a final answer, on a step limit, on a repeated call, or on a human refusal. A loop with no stop is a bill.

!!! warning "Where it breaks"

    A tool result is untrusted text. If the tool can act again, the result can point the next lap at an action the user did not ask for.

    A step limit that is never hit in testing will be hit on the first confused task, or it will be so high that it never saves you.

!!! example "Your turn"

    Set a stop rule for three identical `get_order` calls.

!!! question "Check yourself"

    What do you return to the user when that rule fires?

??? success "Answers"

    Stop the loop and say you could not finish, with the last observation. A fourth identical call is not new evidence.

## Go further

- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Workflows and agents](workflows-and-agents.md)
