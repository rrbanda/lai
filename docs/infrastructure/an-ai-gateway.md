---
title: "An AI gateway"
description: "The gateway is where identity, limits, and routing sit in front of the models."
---

!!! abstract "You can explain"

    The gateway is where identity, limits, and routing sit in front of the models.

## See it

Every application calls one host, `https://models.example`, instead of ten vendor URLs. The gateway checks who is calling, counts the tokens, and chooses a model. The application does not hold ten keys, and it does not get to skip the count.

The Kubernetes Gateway API specifies this shape for ordinary services: a gateway, routes, and policy attached to them. An AI gateway is that job plus model policy. Which model, which key, which quota, which region.

## Three moves

1. **Identity.** The caller has a name. A missing credential is rejected. The model never sees an anonymous call.
2. **Limits.** A quota on tokens, requests, or spend, per caller. A limit that is not enforced is a comment. When the caller hits it, return an error they can handle.
3. **Routing.** A cascade, a replica that already holds the prefix, or a region is a decision the gateway can make. The application sends a task. It does not pick a machine.

!!! warning "Where it breaks"

    A gateway that logs full prompts stores the secrets and the personal data the applications were trying not to scatter. Log the identity, the model, the token count, and the status. Log the prompt only under a rule you can defend.

    A path around the gateway, "just this once," is the path that skips the quota.

!!! example "Your turn"

    One service calls a vendor with a key in its own config. The gateway already exists.

!!! question "Check yourself"

    What policy is that service missing?

??? success "Answers"

    All of it. Identity, the quota, and the route are whatever that service remembered to code. Point it at the gateway and take the vendor key out of the service.

## Go further

- [Kubernetes Gateway API](https://gateway-api.sigs.k8s.io/)
- [Scale, availability, and confidential inference](scale-availability-and-confidential-inference.md)
