---
title: "Releasing and versioning a model change"
description: "A prompt, a weight file, and a config each need a version you can roll back."
---

!!! abstract "You can explain"

    A prompt, a weight file, and a config each need a version you can roll back.

## See it

Tuesday's answers differ from Monday's. The model name on the invoice is the same. What changed was the system prompt, or a tool description, or a weight file behind a stable name.

A release is the triple you can name: the prompt hash, the weight digest, and the config that points at them. Rollback is serving the previous triple. "Latest" is not a version. It is whatever is there now, which is the thing you are trying to undo.

## Three moves

1. **Name each piece.** A prompt is a version even when no weight changed. A config that selects the model is a version. A weight file is a digest, not a filename that gets overwritten.
2. **Ship one triple.** The thing in production is a pointer to those three. Changing the pointer is the release. Editing the file in place is an unrecorded release.
3. **Keep the last one serving.** Rollback is a pointer move, which you can do only if the previous prompt, weights, and config are still there.

!!! warning "Where it breaks"

    A vendor who updates a model behind a name you do not pin will change your behaviour with no commit of yours. Pin the snapshot they offer, or accept that your tests describe a moving target.

    A rollback of the weights that leaves the new prompt in place is a third system, the one you did not test.

!!! example "Your turn"

    The only change today is a sentence in the system prompt. No weight file moved.

!!! question "Check yourself"

    What do you version, and what do you have to be able to restore?

??? success "Answers"

    The prompt. Give it a hash, run the evaluation, and keep the previous text. Restoring the weights would not undo this change, because the weights did not change.

## Go further

- [An experiment loop](an-experiment-loop.md)
