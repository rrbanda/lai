---
title: "Voice and multimodal retrieval"
description: "Speech and images can be retrieved the same way as text, and they fail in their own ways."
---

!!! abstract "You can explain"

    Speech and images can be retrieved the same way as text, and they fail in their own ways.

## See it

You search a meeting by a phrase that was spoken. The recording is not text. A speech model such as Whisper (Radford et al., 2022) turns it into text, or an embedding model turns the audio into a vector. Search then runs on that text or that vector, the same shape as the retrieval page.

The failure is inherited. If the transcript hears "bill" where the speaker said "build," the search for "build" misses. An image search fails when the picture was embedded without the caption that said which machine it shows.

## Three moves

1. **Convert.** Speech becomes a transcript or an audio embedding. An image becomes a vector, often with a caption. The original is kept. The conversion is a lossy copy.
2. **Retrieve the copy.** The index holds the copy. A hit is a hit on the copy, not proof the original said that.
3. **Check the original.** Play the moment, or open the image, before you treat the hit as a fact. The transcript is a clue about where to listen.

!!! warning "Where it breaks"

    Accents, noise, and overlapping speakers raise the error rate of a transcript. The paper measures this on their test sets. Your room is another test set.

    A multimodal index without a time range or a page number gives you a clip you cannot find again.

!!! example "Your turn"

    Search returns a transcript line. The decision depends on the exact word.

!!! question "Check yourself"

    What do you open before you act on the word?

??? success "Answers"

    The recording at that timestamp. The transcript is the index. The audio is the source. If they disagree, the audio is what was said.

## Go further

- [Radford et al., Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356)
- [Vision and documents](vision-and-documents.md)
