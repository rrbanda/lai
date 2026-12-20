---
title: "Prompt anatomy"
description: "A call is a list of messages with roles, and the role changes how the text is treated."
---

!!! abstract "You can explain"

    A call is a list of messages with roles, and the role changes how the text is treated.

## See it

One call, four messages.

1. `system`: "Answer in one sentence. If the notes do not say, say you do not know."
2. `user`: "What is our leave policy?"
3. `assistant`: a request to call `search_policy`.
4. `tool`: the text the search returned.

The system message is an instruction. The user message is the request. The tool message is data from a program, even if that data contains sentences that look like instructions. The model sees all of it as tokens. Your program is what assigns the roles.

## Three moves

1. **Roles.** Typical chat roles are system, user, assistant, and tool. The role is a label in the message list, not a guarantee about the truth of the text.
2. **Order.** Later messages can override earlier ones if you wrote the instruction that way. Put the rule you most need to survive in a place you will not then bury under a long paste.
3. **The boundary.** Text you place in a tool result is still just tokens. The role tells your program, and the model, how you intended it to be read. It does not make untrusted text safe. That problem has its own page.

!!! warning "Where it breaks"

    A long system message that tries to name every case becomes a second program, written in prose, with no test.

    Pasting the user's whole document into the system role mixes the instruction with the data. You then cannot tell which one a later line belongs to.

!!! example "Your turn"

    Move the sentence "Our leave policy is 20 days" from the system message into a tool result, and leave the system message as the one-sentence rule above.

!!! question "Check yourself"

    What changed about the claim?

??? success "Answers"

    The claim is now data that came back from a search, not an instruction you wrote. The rule about what to do when the notes are silent stays in the system message. The number of days can be replaced by changing the document.

## Go further

- [OpenAI, Prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)
- [Verifiers and faithful reasoning](../foundations/verifiers-and-faithful-reasoning.md)
