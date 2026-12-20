---
title: "MCP in an organisation"
description: "The same protocol needs identity, a registry, and a record once more than one team uses it."
---

!!! abstract "You can explain"

    The same protocol needs identity, a registry, and a record once more than one team uses it.

## See it

One engineer runs a server on a laptop and points a client at it. That is a prototype.

Ten teams, and a server that can read customer records, is a different system. Someone has to say which servers exist, which identity a client presents, and which calls were made. The protocol does not do that. It carries the messages.

## Three moves

1. **A registry.** A list of servers you allow, with an owner and a purpose. A server that is not on the list is not reachable from the agent platform.
2. **An identity.** The client acts as a named principal, with the least access that principal needs. "The agent's key" should not be a shared admin key.
3. **A record.** Who called which tool, with which arguments that are safe to store, and what the result status was. You will need this when a call was wrong.

!!! warning "Where it breaks"

    A shared token for every agent means every agent can do what the most privileged one can do.

    A registry you do not check will fill up with servers nobody owns. An unowned server that can read production data is an incident waiting on a prompt.

!!! example "Your turn"

    A team wants their server available to every agent in the company by default.

!!! question "Check yourself"

    What do you ask them to name before you add it?

??? success "Answers"

    The owner, the data it can read, the actions it can take, and the principals that should be allowed to call it. "Everyone" is not a principal you can review.

## Go further

- [Model Context Protocol specification](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [The Model Context Protocol](the-model-context-protocol.md)
