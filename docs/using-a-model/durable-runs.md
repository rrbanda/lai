---
title: "Durable runs"
description: "A run that can stop and start again needs a record of what already happened."
---

!!! abstract "You can explain"

    A run that can stop and start again needs a record of what already happened.

## See it

A run books a ticket, then the process dies before it sends the mail. On restart, a run with no record books a second ticket. A run with a record sees "ticket 18 already created" and sends the mail once.

The record is a log of steps and their results, written before the side effect is considered done. Anthropic's long-running harness uses the same idea across sessions: a progress file and a commit, because the next session does not remember the previous one.

## Three moves

1. **Write the intent, then do it.** Record "about to create the ticket" in a store that survives the process. If you crash, the restart can see the intent.
2. **Make the step safe to repeat.** Creating ticket 18 twice is the bug. A step that notices "18 exists" and does nothing is safe to run again. That property is idempotence.
3. **Restart from the log.** The new process reads the log. It does not ask the model to recall what happened. The model can be called again for the next decision. The past steps stay in the log.

!!! warning "Where it breaks"

    A log written after the side effect still double-sends if you crash in between.

    A log in the model's context dies with the window. Durable means a store outside the call.

!!! example "Your turn"

    Put these in order for "send the mail": write "send mail for ticket 18" to the log, send the mail, mark the log line done.

!!! question "Check yourself"

    Where is the crash that would send twice if you swap the first two?

??? success "Answers"

    If you send and then crash before the log is written, the restart sends again. Write the intent first, and make the send notice that ticket 18 was already sent.

## Go further

- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [What a harness is](what-a-harness-is.md)
