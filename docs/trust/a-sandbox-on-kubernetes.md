---
title: "A sandbox on Kubernetes"
description: "The cluster can start the box, apply a policy, and test that the policy holds."
---

!!! abstract "You can explain"

    The cluster can start the box, apply a policy, and test that the policy holds.

## See it

Kubernetes will run a pod wherever the scheduler finds room. A sandbox is not the default. You have to say which pods are allowed to do what.

Pod Security Standards are three named policies. Privileged is wide open. Baseline is a middle set. Restricted is the tightest of the three: no privileged containers, no host namespaces, no host paths, and a restricted set of volumes and users. The standard is a document. A label on a namespace is what makes the API server reject a pod that breaks it.

A network policy is a separate object. Without one, pods can talk to each other. The sandbox is not done when the pod starts. It is done when a forbidden pod is rejected and a forbidden connection fails.

## Three moves

1. **Admit.** Use the restricted profile for the namespace that runs agent code. A pod that asks for the host network or a host path should never be scheduled there.
2. **Connect.** Default-deny the network, then allow the few destinations the task needs. Egress is the next page. This page is where the policy object lives.
3. **Test.** Submit a pod that violates the profile and confirm it is rejected. Open a connection that the policy forbids and confirm it fails. A policy you have not watched fail is a file.

!!! warning "Where it breaks"

    A restricted pod on a node that also runs a privileged pod shares a kernel with that pod. The profile is per pod. The kernel is per node.

    A cluster administrator can grant an exception. The exception is the new policy. Write it down, or you no longer know what the sandbox is.

!!! example "Your turn"

    The namespace is labelled restricted. Someone adds a pod that sets `hostNetwork: true`.

!!! question "Check yourself"

    What should the API server do, and how do you know it did?

??? success "Answers"

    Reject the pod. You know because you tried it, or because the audit log shows the denial. A label you never tested is a hope that the admission plugin is on.

## Go further

- [Kubernetes, Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Sandbox runtimes](sandbox-runtimes.md)
