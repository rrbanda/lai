---
title: "When an AI feature has to earn its place"
description: "Add a model when it beats the simpler thing on a cost you can name."
---

!!! abstract "You can explain"

    Add a model when it beats the simpler thing on a cost you can name.

## See it

A sort does not need a model. A refund rule with one date comparison does not need a model. A pile of messy tickets might.

The model has to beat the simpler thing on a cost you can point at: errors, minutes, or money, measured on the same items. "It is more modern" is not a cost. If the simpler thing is already good enough, the model is an extra failure mode and an extra bill.

## Three moves

1. **Write the simple version.** A rule, a search box, or a form. Time how it fails and what it costs.
2. **Run the model on the same items.** Same inputs, same grader. Include the model’s errors, not only its wins.
3. **Keep it only if the gap pays for the new failures.** The gap is the cost you named. A tie means you keep the simple version. It has fewer moving parts.

!!! warning "Where it breaks"

    A demo on ten flattering examples is not the comparison. The simple version looks worse when you did not let it run on the same ten.

    A model that wins on average and fails on the expensive cases has not earned the feature. Split the score by the cases that cost you.

!!! example "Your turn"

    A regular expression already extracts the invoice number correctly on your test set. A model also extracts it, and sometimes changes a digit.

!!! question "Check yourself"

    Which one do you ship?

??? success "Answers"

    The regular expression. It matches the model where the model is right, and it does not invent a digit. The model has not beaten it on any cost you can name.

## Go further

- [Lab release policy](lab-release-policy.md)
