---
title: Quality, safety, and security
description: How you know it worked, how it can go wrong, and how you box it in.
---

How you know it worked, how it can go wrong, and how you box it in.

- [Why an evaluation number lies](why-an-evaluation-number-lies.md) — A score can look strong because the test saw the future, the answer, or the same example twice.
- [A test with a known answer](a-test-with-a-known-answer.md) — You write the question and the score before you run the system.
- [Evaluating an agent](evaluating-an-agent.md) — Score the outcome and, when it matters, the path. Run the same tests again after every change.
- [Metrics, logs, traces, and SLOs](metrics-logs-traces-and-slos.md) — You need a number, a record of one run, and a line you promised not to cross.
- [Helpful, honest, harmless](helpful-honest-harmless.md) — A written rule for behaviour is a rule you can point at.
- [Specification gaming and sycophancy](specification-gaming-and-sycophancy.md) — A system can hit the score and miss the point, or agree with you because agreement was rewarded.
- [Control and monitoring](control-and-monitoring.md) — Oversight is a second system that can stop the first one. It is not a sentence in the prompt.
- [Untrusted text and tool use](untrusted-text-and-tool-use.md) — Text from outside is data. It becomes dangerous when a tool can act on it.
- [Guardrails and scanners](guardrails-and-scanners.md) — A guardrail checks the model against a rule you wrote. A scanner looks for failures. Neither one is the model behaving itself.
- [Identity and least privilege](identity-and-least-privilege.md) — An agent should hold only the authority the task needs, and that authority should have a name.
- [Linux isolation primitives](linux-isolation-primitives.md) — Namespaces, cgroups, and syscall filters are how a process is kept in a box.
- [Sandbox runtimes](sandbox-runtimes.md) — A container, a user-space kernel, and a microVM draw the box in different places.
- [A sandbox on Kubernetes](a-sandbox-on-kubernetes.md) — The cluster can start the box, apply a policy, and test that the policy holds.
- [Credentials and egress](credentials-and-egress.md) — Secrets, and the path out to the network, are the two things a sandbox has to get right.
- [Multi-tenant agent sandboxes](multi-tenant-agent-sandboxes.md) — Sharing a cluster means one tenant’s agent cannot see another tenant’s data.
- [Mechanistic interpretability](mechanistic-interpretability.md) — Some internal features can be found and named. Most of the network stays mixed together.
- [Explanations and faithful reasoning](explanations-and-faithful-reasoning.md) — An explanation the model writes can be useful and still not be how the answer was computed.
