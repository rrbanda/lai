---
title: "How a coding agent is put together"
description: "A coding agent is a model, a worktree, and a set of permissions around edits."
---

!!! abstract "You can explain"

    A coding agent is a model, a worktree, and a set of permissions around edits.

## See it

The model proposes a diff. A worktree is a separate checkout, so the proposal does not land on the branch you are reading until something accepts it. Permissions decide which commands may run and which paths may change.

Anthropic's harness note is about the part that is not the model. A long coding task spans many context windows, and each new window starts with no memory. They use an initializer session to leave a progress file and a git commit, and later sessions to make a small change and leave artefacts. The model still only proposes. The harness is what keeps the proposal off the main branch and what the next session reads.

## Three moves

1. **A worktree.** The agent edits a copy. You can throw the copy away. The branch you ship is updated by a commit you accept.
2. **Permissions.** Read is not write. A test command is not a network command. The allow list is in the harness, not in a sentence the model can talk itself out of.
3. **A record.** The progress file and the commit are what the next session knows. The previous window is gone.

!!! warning "Where it breaks"

    A worktree that can push to the default branch is not a sandbox. It is a deploy path with a model on it.

    A high-level prompt and a loop, with no progress file, is what their note says falls short of a large job. The model rediscovers the task every session, or declares it done.

!!! example "Your turn"

    The agent may run tests and edit files in the worktree. It asks to push to the default branch.

!!! question "Check yourself"

    Which permission answers, and where does that answer live?

??? success "Answers"

    The harness refuses. The permission is not a line in the prompt. The push is a different action from editing the worktree, and it was not on the list.

## Go further

- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [Releasing and versioning a model change](../infrastructure/releasing-and-versioning-a-model-change.md)
