---
title: "Sandbox runtimes"
description: "A container, a user-space kernel, and a microVM draw the box in different places."
---

!!! abstract "You can explain"

    A container, a user-space kernel, and a microVM draw the box in different places.

## See it

You are about to run an agent's shell. Three runtimes will all say the process is "in a sandbox." They put the wall in different places.

A container uses the Linux primitives on the previous page. The process makes system calls to the host kernel. The kernel is shared with every other container on the machine.

gVisor puts a user-space kernel in front. The process's system calls are intercepted and handled there, and a smaller set reaches the host. The project describes this as a sandbox that implements the Linux interface in user space.

Firecracker starts a small virtual machine with its own kernel, for short-lived services. The guest does not share a kernel with the host. You pay for a VM, which is a different cost and a different failure mode than a container.

## Three moves

1. **Container.** Fast to start, shared kernel, isolation equal to the namespaces, cgroups, and filters you configured.
2. **User-space kernel.** More of the Linux interface is reimplemented outside the host kernel. A bug in a handled call need not be a bug in the host. A bug in the interceptor can be.
3. **MicroVM.** A guest kernel. The host's attack surface is the hypervisor and the device model, not the whole Linux syscall list. Startup and memory are part of the price.

!!! warning "Where it breaks"

    The name "sandbox" does not say which of the three you bought. Ask where a system call goes.

    A microVM with a host directory mounted in, and a container with the host's docker socket mounted in, have both handed the guest a way out. The runtime did not do that. The mount did.

!!! example "Your turn"

    The agent needs to compile code and must not see other tenants' files. You do not need to start it in milliseconds.

!!! question "Check yourself"

    Which wall are you paying for, and what do you still have to refuse to mount?

??? success "Answers"

    A guest kernel, if you can afford the microVM, or a user-space kernel if you cannot. Either way you refuse a mount of the host filesystem and a mount of the host's control socket. The runtime does not refuse those for you.

## Go further

- [Firecracker](https://github.com/firecracker-microvm/firecracker)
- [Linux isolation primitives](linux-isolation-primitives.md)
