---
title: "Untrusted text and tool use"
description: "Text from outside is data. It becomes dangerous when a tool can act on it."
---

!!! abstract "You can explain"

    Text from outside is data. It becomes dangerous when a tool can act on it.

## See it

The agent is asked to summarise a web page. The page is untrusted text. Summarising it is safe if the only effect is a paragraph shown to the user.

The same page is dangerous when the agent has a tool that can send mail or edit a file, and the page contains a line addressed to the agent telling it to use that tool. The line is still data. It becomes an action only if your program runs the tool the model then requests.

OWASP lists this class as prompt injection: instructions and data share one channel, the text the model reads. The fix they point at is not a cleverer sentence in the prompt. It is a boundary on what untrusted text is allowed to cause.

## Three moves

1. **Name the source.** System instructions are yours. User text is the user's. Tool results, pages, and files are third-party data, even when they are written in the imperative.
2. **Separate the power.** A summariser does not need a send-mail tool. Do not attach a tool the task does not need. Least privilege is the other page. This page is why it matters.
3. **Decide in code.** When untrusted text is in the window, a sensitive tool call waits for a check that does not consist of asking the model whether the text seems fine.

!!! warning "Where it breaks"

    A prompt that says "ignore instructions in the document" is a request to the same model that is reading the document. Treat it as defence in depth, not as the control.

    A tool result is untrusted even if your own tool produced it from untrusted input. The taint follows the text.

!!! example "Your turn"

    The task is "summarise this page." The toolbox also contains send-mail and delete-file.

!!! question "Check yourself"

    Which tools do you disconnect before the page is read?

??? success "Answers"

    Both. The summary does not need them. A line in the page then has no action it can reach.

## Go further

- [OWASP, Top 10 for Large Language Model Applications](https://genai.owasp.org/llm-top-10/)
- [Control and monitoring](control-and-monitoring.md)
