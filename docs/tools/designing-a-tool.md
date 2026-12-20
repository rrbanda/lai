---
title: "Designing a tool"
description: "A good tool has a small schema, a clear error, and a short result."
---

!!! abstract "You can explain"

    A good tool has a small schema, a clear error, and a short result.

## See it

Anthropic's note on writing tools for agents treats a tool as a contract between a deterministic program and a model that is not deterministic. The same arguments should give the same result. The model will not call the tool the same way every time.

Their principles include: build the tools the task needs and not a copy of your whole API; namespace names so two tools are not easy to confuse; return context the agent can act on; keep the response short; and write the description as carefully as a prompt.

A bad tool is `run(query: string)` against a database. A better tool is `get_order(order_id: integer)`.

## Three moves

1. **One action.** A tool does one thing a person could name. If the description needs "and," it is probably two tools.
2. **A small schema.** Required arguments, types, and the few enums that are legal. A long prose argument is a place for the model to hide a second instruction.
3. **A short, useful result.** Return the fields the next step needs, and an error that says what was wrong. A full internal object spends the context window and leaks fields the agent should not see.

!!! warning "Where it breaks"

    A tool named like an internal function, with a description written for another programmer, gets miscalled. The model reads the description. It does not read your codebase.

    A result that dumps a whole record will, on some run, include a field you later wish had stayed on the server.

!!! example "Your turn"

    Split `manage_customer(action, payload)` into tools. `action` can be `read`, `email`, or `delete`.

!!! question "Check yourself"

    How many tools, and which one needs a person to approve?

??? success "Answers"

    Three tools. `read` can be broad. `email` and `delete` are separate, because they have different harm, and `delete` is the one that waits for a person. One tool with a string action hides that difference inside an argument.

## Go further

- [Anthropic, Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)
- [Function calling](function-calling.md)
