---
title: "Linux isolation primitives"
description: "Namespaces, cgroups, and syscall filters are how a process is kept in a box."
---

!!! abstract "You can explain"

    Namespaces, cgroups, and syscall filters are how a process is kept in a box.

## See it

A process on Linux can see the whole machine unless you change its view. Three knobs do different jobs.

A namespace gives the process its own view of one resource. A PID namespace means it sees only a subset of processes. A mount namespace means it sees its own filesystem tree. A network namespace means it sees its own interfaces. The man page lists the kinds. None of them limits how much CPU the process may burn.

A cgroup limits the burn: CPU, memory, and the number of processes. A seccomp filter decides which system calls the kernel will accept from this process. A call that is not on the list fails.

## Three moves

1. **Hide.** Namespaces. The process does not get a name for the thing you did not put in its view.
2. **Meter.** Cgroups. A process that cannot see other tenants can still exhaust the machine. Put a limit on memory and CPU.
3. **Refuse calls.** Seccomp. Even inside a namespace, a dangerous system call is how a kernel bug gets reached. Filtering the calls shrinks that surface. It does not remove the shared kernel.

!!! warning "Where it breaks"

    These three share the host kernel. A bug in that kernel is outside the box. A container is not a separate machine.

    A namespace you forgot is a hole you cannot see from the inside. A mount of the host's filesystem undoes the mount namespace. Do not treat a default container as the three knobs set correctly.

!!! example "Your turn"

    You put the agent in a PID namespace and stop there.

!!! question "Check yourself"

    What can it still do to the host?

??? success "Answers"

    It can still use the host's network, fill the host's disk, and burn the host's CPU, because you did not add a network namespace, a cgroup, or a syscall filter. Hiding processes was one of the three.

## Go further

- [Linux namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html)
- [Identity and least privilege](identity-and-least-privilege.md)
