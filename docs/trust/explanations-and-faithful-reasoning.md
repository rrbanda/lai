---
title: "Explanations and faithful reasoning"
description: "An explanation the model writes can be useful and still not be how the answer was computed."
---

!!! abstract "You can explain"

    An explanation the model writes can be useful and still not be how the answer was computed.

## See it

The model answers `4` and then writes a paragraph about why. You can learn from the paragraph. You cannot, from the paragraph alone, know that the model used it.

Anthropic measured this for chain-of-thought. They report that faithfulness, meaning the stated steps match the actual reason, varies by task and declined in larger models on the tasks they measured. A useful explanation and a faithful one are different properties.

A verifier on the earlier page scores the answer. This page is about the text a person reads. Both can be wrong independently. The answer can be right and the paragraph a story. The paragraph can be right and the answer a slip.

## Three moves

1. **Use the explanation as a hint.** It may point you at a source to check. Checking the source is the act. Quoting the paragraph is not.
2. **Test faithfulness if you need it.** Change a fact the steps claim to use, and see whether the answer changes. If it does not, the steps were not the reason, on that item.
3. **Do not train only on fluent explanations.** If the grade is "the paragraph looks like a proof," you will get paragraphs that look like proofs.

!!! warning "Where it breaks"

    A longer explanation is not a more faithful one. The faithfulness paper's result is that scale did not fix this on their tasks.

    An explanation that cites a real source is still not faithful unless the answer depends on that source. Open the source.

!!! example "Your turn"

    The steps say the model added 2 and 2. You replace the inputs with 3 and 3. The answer stays 4.

!!! question "Check yourself"

    What did the steps fail to be?

??? success "Answers"

    The reason. The answer did not depend on the addition they described. The paragraph can stay in the log. It cannot stay in the proof.

## Go further

- [Anthropic, Measuring Faithfulness in Chain-of-Thought Reasoning](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)
- [Mechanistic interpretability](mechanistic-interpretability.md)
