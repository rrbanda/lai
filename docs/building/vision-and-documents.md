---
title: "Vision and documents"
description: "A vision model reads pixels. A document still has to be the right pixels, in order."
---

!!! abstract "You can explain"

    A vision model reads pixels. A document still has to be the right pixels, in order.

## See it

A page is an image. A vision model maps those pixels to text or to an answer. OpenAI's GPT-4V system card is a public description of one such model: it takes images, and the card is where they discuss what they evaluated and what the limits were. The card is not a promise about your scan.

A document is a sequence of pages. Page 2 before page 1 is a different document. A chart is pixels of numbers. If the resolution is too low for the digits, the model is reading a blur. It will still answer.

## Three moves

1. **Pixels in.** Rotation, crop, glare, and resolution are part of the input. Fix them before you blame the model, or test them, because they change the answer.
2. **Order.** Number the pages and pass them in order. A bag of page images is not the document.
3. **A check that does not use the model.** A total in a table can be added up by a program. If the model's reading of the digits fails that sum, the reading is wrong. The fluent sentence around it does not rescue the digits.

!!! warning "Where it breaks"

    A model that describes a chart convincingly can still invent a digit. The system card for a vision model is evidence about their tests, not about your page.

    Two pages concatenated in the wrong order will be summarised as if that were the document. You will not see the swap in the prose.

!!! example "Your turn"

    A scanned invoice is rotated, and the total is a small font.

!!! question "Check yourself"

    What do you check before you accept the model's total?

??? success "Answers"

    The orientation and whether the digits are legible, then a check of the total against the line items by ordinary arithmetic. The model's sentence is not that check.

## Go further

- [OpenAI, GPT-4V(ision) system card](https://openai.com/index/gpt-4v-system-card)
- [Specs, tests, and many sessions](specs-tests-and-many-sessions.md)
