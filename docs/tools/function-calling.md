---
title: "Function calling"
description: "The model asks for a function. Your program runs it and sends the result back."
---

!!! abstract "You can explain"

    The model asks for a function. Your program runs it and sends the result back.

## See it

You expose one function, `get_order`, with one argument, `order_id`.

The user says "Where is order 17?" The model does not look up the order. It returns a structured request: call `get_order` with `order_id` 17. Your program checks that 17 is an integer, runs the query, and sends back `status: shipped`. The next model call sees that text and writes the reply.

If the model prints `get_order(17)` as prose, nothing has run. The call happens only when your program recognises the structured request and executes it.

## Three moves

1. **A schema.** Name, description, and arguments, written so a wrong argument is obvious. The model chooses a name from this list. It does not invent a function you did not list, except as text you should ignore.
2. **Your execution.** Validate the arguments. Run the function. Catch the error and return the error as data, in words the model can use on the next lap.
3. **The result is data.** Put the return value in a tool message. The model reads it. It still does not have a database. It has the text you sent.

!!! warning "Where it breaks"

    A schema that accepts a free-form string will accept a string you did not mean to run. Validate types and allowed values before you do anything.

    A tool result that includes an instruction is still a tool result. Treat it as data when you decide what the program is allowed to do next.

!!! example "Your turn"

    The model asks for `get_order` with `order_id` equal to `"latest"`. Your schema says the argument is an integer.

!!! question "Check yourself"

    What does your program return, and what does it refuse to do?

??? success "Answers"

    It does not run the query. It returns an error that the argument must be an integer. The model can ask the user which order. The string never reaches the database.

## Go further

- [OpenAI, Function calling](https://platform.openai.com/docs/guides/function-calling)
- [Agent memory](../using-a-model/agent-memory.md)
