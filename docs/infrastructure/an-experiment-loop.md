---
title: "An experiment loop"
description: "Change, measure, keep or revert. The record is part of the loop."
---

!!! abstract "You can explain"

    Change, measure, keep or revert. The record is part of the loop.

## See it

You change one thing: the prompt, the model, or the tool description. You run the same evaluation you wrote before the change. The number gets better, or it does not. You keep the change or you revert it. You write down which one you did.

A chat transcript of "this feels better" is not the loop. The loop has a frozen test, one change, and a decision.

## Three moves

1. **One change.** If you change the prompt and the model in the same run, you do not know which one moved the number.
2. **The same test.** The items and the grader are the ones from before the change. A new test is a new experiment, and it does not get compared as a regression.
3. **A record.** The prompt hash, the model name, the score, and keep or revert. The next person should not have to reconstruct it from a chat log.

!!! warning "Where it breaks"

    Running the test ten times and keeping the best run is not an improvement. It is sampling the noise.

    A test you edited after you saw the new output measures the edit, not the change you meant to test.

!!! example "Your turn"

    The score rises by a little. You also rewrote two test items because they looked unfair.

!!! question "Check yourself"

    Can you keep the change?

??? success "Answers"

    Not from that run. Put the test items back, or score both the old and the new system on the new items and on the old items. Otherwise you do not know what moved.

## Go further

- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Agent platforms](agent-platforms.md)
