---
title: "Credentials and egress"
description: "Secrets, and the path out to the network, are the two things a sandbox has to get right."
---

!!! abstract "You can explain"

    Secrets, and the path out to the network, are the two things a sandbox has to get right.

## See it

The agent can read a file and open a socket. Those two abilities are the whole problem.

A secret in the prompt is in the model's context, in the log if you log prompts, and in any tool result the model decides to copy. A secret in an environment variable is better only if the process cannot print its environment into the prompt. Kubernetes documents that Secrets are, by default, stored unencrypted in etcd. Anyone with API access, or access to etcd, can read them. Turn on encryption at rest, and still do not treat the Secret as something the model should read aloud.

Egress is the socket. A sandbox that can connect anywhere can send whatever it can read to anywhere. Default-deny, then allow the hosts the task needs.

## Three moves

1. **Keep the secret out of the model.** Inject it into the tool that needs it. The model asks for "charge the card." The tool holds the key. The model never sees the key.
2. **Store it as a secret, and mean it.** Access control on who can read it, encryption at rest if the platform's default is only encoding, and rotation when a run might have leaked it.
3. **Close the network.** No route you did not name. An allow list of hosts is the policy. A block list of bad hosts is a list of the ones you have already heard of.

!!! warning "Where it breaks"

    A tool that returns the secret "so the model can check it" has put the secret in the window. The check belongs in the tool.

    An allow list that includes a metadata service, or the whole public internet, is not a list. It is the network.

!!! example "Your turn"

    The model says it needs the API key in the prompt to call the API.

!!! question "Check yourself"

    What do you change instead?

??? success "Answers"

    The tool. The tool reads the key and makes the call. The model receives the result, not the key. If the only design is "the model holds the key," you do not have a sandbox around the key.

## Go further

- [Kubernetes, Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
- [A sandbox on Kubernetes](a-sandbox-on-kubernetes.md)
