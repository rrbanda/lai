---
title: "The Model Context Protocol"
description: "A protocol for one program to offer tools, resources, and prompts to another."
---

!!! abstract "You can explain"

    A protocol for one program to offer tools, resources, and prompts to another.

## See it

A server offers three kinds of things. A tool is an action, such as "look up an order." A resource is data the client can read, such as a file. A prompt is a template the client can fill in.

The client is the agent program. It asks the server what it offers, shows the model the tools it is willing to expose, and, when the model asks, calls the server and returns the result.

Anthropic introduced the protocol in November 2024. Their later note on code execution describes it as an open standard for connecting agents to external systems, with servers and SDKs built across languages. The protocol is the shape of the messages. It is not a permission system. Your client decides what is allowed to run.

## Three moves

1. **Discover.** The client lists tools, resources, and prompts. Loading every tool from every server into the window is legal and often wasteful. Anthropic describes that overload as a reason some agents then call tools through code instead of pasting every schema into the prompt.
2. **Call.** A tool call is a named request with arguments. The server returns a result or an error. The model does not open the socket.
3. **Trust the edge.** The server is another program. Pointing a client at a server you did not review is giving that server a way to receive arguments and return text your model will read.

!!! warning "Where it breaks"

    A standard message shape is not an approval. Two servers with the same tool name are not the same tool.

    A resource the server returns can contain text aimed at the model. The protocol will deliver it. Your harness decides whether it is data or an instruction.

!!! example "Your turn"

    You have two servers that both offer a tool named `search`.

!!! question "Check yourself"

    What do you show the model so it cannot call the wrong one?

??? success "Answers"

    A namespaced name, and a description that says which corpus it searches. If you cannot tell them apart from the text you show the model, the model cannot either.

## Go further

- [Model Context Protocol specification](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Anthropic, Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)
- [Designing a tool](designing-a-tool.md)
