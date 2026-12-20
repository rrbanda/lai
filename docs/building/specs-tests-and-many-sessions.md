---
title: "Specs, tests, and many sessions"
description: "The spec and the tests are the assignment. Extra sessions do not replace them."
---

!!! abstract "You can explain"

    The spec and the tests are the assignment. Extra sessions do not replace them.

## See it

You can run another session. The failing test is still failing. Another hour of the agent does not change what the test checks. It changes how much transcript you have.

The assignment is the spec, which says what done means, and the tests, which fail when it is not done. Sessions are how the work gets attempted. Anthropic's harness note says compaction of a long transcript was not enough to finish a large app from a high-level prompt. The missing piece was a record and a small next step, not one more undifferentiated session.

## Three moves

1. **A spec.** A written description of done, short enough that a test can miss it on purpose. "Build the product" is not a spec.
2. **A test that fails first.** Write the check before the session that claims to satisfy it. A session that cannot make the test fail for the right reason is not aimed at the assignment.
3. **A session that does one step.** Leave the tree compiling and the progress file honest. The next session starts from that, not from a summary that says "mostly done."

!!! warning "Where it breaks"

    A session graded by the agent's own "done" will stop when the agent is tired of the task. The test does not get tired.

    Ten sessions against a vague spec produce ten interpretations. You will not know which one you meant.

!!! example "Your turn"

    The agent says the feature is complete. The test you wrote beforehand is red.

!!! question "Check yourself"

    What is the status of the task?

??? success "Answers"

    Not done. The test is the assignment. Another session is allowed. Changing the test to match the code, after seeing the code, is a different and worse outcome.

## Go further

- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [How a coding agent is put together](how-a-coding-agent-is-put-together.md)
