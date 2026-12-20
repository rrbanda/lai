---
title: "What a run costs"
description: "The bill is tokens, tool calls, and retries, divided by tasks that actually finished."
---

!!! abstract "You can explain"

    The bill is tokens, tool calls, and retries, divided by tasks that actually finished.

## See it

One task reads 20,000 tokens of input, writes 2,000 tokens of output, and calls three tools. It then fails the test and is retried once, with the same shape. Two runs. One finished task, if you are lucky, and in this telling the retry also fails. Finished tasks: zero. The bill is not zero.

The price per token is on the vendor's page and changes. This page does not invent one. The structure does not change when the price does. You add input, output, tool fees, and retries. You divide by tasks that finished. A failed run is in the numerator and not in the denominator.

## Three moves

1. **Count the units.** Input tokens, output tokens, tool calls, and how many times you started over. Cache hits are a discount only if the vendor's bill says so. Do not assume one.
2. **Count the finishes.** A task that errored, or that a person had to redo, is not a finish. The cost per finish goes up when retries do.
3. **Compare to the alternative.** The cost of a person doing it, or of the simple rule, on the same finished tasks. A cheap run that does not finish is more expensive than a dearer one that does.

!!! warning "Where it breaks"

    Averaging cost per call hides a retry storm. Ten cheap failures and one success is not the cost of the success. It is eleven calls.

    A cached prefix looks free until the prefix changes and every call pays full price again.

!!! example "Your turn"

    Ten tasks. Eight finish on the first try. Two are retried once and then finish. Every try costs the same.

!!! question "Check yourself"

    How many tries are in the bill, and what is the cost per finished task in tries?

??? success "Answers"

    Twelve tries, ten finishes, so 1.2 tries each. Reporting "one try" drops the two retries and understates the bill by a sixth.

## Go further

- [When an AI feature has to earn its place](when-an-ai-feature-has-to-earn-its-place.md)
