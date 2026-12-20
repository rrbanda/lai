---
title: "Tokens"
description: "The model does not see words. It sees pieces of text you can count."
---

!!! abstract "You can explain"

    The model does not see words. It sees pieces of text you can count.

## See it

OpenAI's `cl100k_base` encoding, the byte-pair encoding used with GPT-4 class models, splits these strings as follows. Another encoding will differ.

- `cat` is one token. ` cat`, with a leading space, is a different token.
- `tokenization` is `token` plus `ization`.
- `don't` is `don` plus `'t`.
- `hello world` is `hello` plus ` world`. The space rides with the second piece.

The model sees integer ids for those pieces. It does not see a list of dictionary words.

## Three moves

1. **A fixed map.** A tokenizer is trained once, then frozen. The same string should always become the same ids.
2. **Pieces, not words.** Frequent strings stay whole. Rare strings break into smaller pieces, down to bytes. A leading space is often part of the next piece in this family of tokenizers.
3. **The count is the cost.** Context length, price, and the work of attention are counted in tokens. Splitting on spaces will not give you that count.

!!! warning "Where it breaks"

    A word count is the wrong budget. Code, URLs, and languages with a different script often use more tokens than an English sentence of the same length.

    Two tokenizers do not share ids. A count you made with one encoding is not the count for another model.

!!! example "Your turn"

    Take the string ` cat` and the string `cat`. Decide, before calling a model, whether a search for one should match the other. In `cl100k_base` they are different tokens, so a rule that compares raw token ids will say they differ.

!!! question "Check yourself"

    Why is the space in ` world` part of the token, and why does that matter for a budget?

??? success "Answers"

    In this encoding the space was merged with the word during tokenizer training, because that pair was frequent. The model is billed and limited in tokens, so a space is not free and a word split is not one unit.

## Go further

- [OpenAI, tiktoken](https://github.com/openai/tiktoken)
- [Andrej Karpathy, Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE)
- [Generalisation and overfitting](generalisation-and-overfitting.md)
