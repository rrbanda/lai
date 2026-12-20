---
title: "Multi-tenant agent sandboxes"
description: "Sharing a cluster means one tenant’s agent cannot see another tenant’s data."
---

!!! abstract "You can explain"

    Sharing a cluster means one tenant’s agent cannot see another tenant’s data.

## See it

Two customers share a cluster. Each has an agent that can read files and call tools. Tenant A asks for a summary of their contracts. The bug is a summary that quotes tenant B.

Sharing the cluster is a cost decision. The isolation is a product requirement. A namespace each is a start. It is not the whole box: network, volumes, credentials, and the node itself can still couple them.

## Three moves

1. **A principal per tenant.** Tenant A's agent presents tenant A's identity. The data store checks that identity. The sandbox is not the authorisation system. It is the backstop for when the agent asks anyway.
2. **No shared writable disk, and no shared network path.** A volume mounted into both pods is a mailbox. A default-allow network is a conversation. Deny both, then add the paths you meant.
3. **A node boundary when the kernel is the risk.** Pods on one node share a kernel. If one tenant can run code, and the other tenant's data is on that node, you are betting on the kernel and on every privileged daemon on the node.

!!! warning "Where it breaks"

    A shared vector index with a missing tenant filter will retrieve B's passage into A's prompt. The sandbox never sees that bug. The query does.

    A cluster-admin credential in any tenant's tool is the end of multi-tenancy. That credential is not per tenant.

!!! example "Your turn"

    The retrieval index holds both tenants. The sandbox is restricted. The query has no tenant filter.

!!! question "Check yourself"

    Which layer failed?

??? success "Answers"

    The query. Isolation in the pod does not add a filter you forgot in the index. Put the tenant predicate in the query, and test it by asking for the other tenant's document and getting nothing.

## Go further

- [Kubernetes, Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Credentials and egress](credentials-and-egress.md)
