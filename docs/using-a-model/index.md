---
title: Using a model
description: How a call becomes a job, a loop, and a limit.
---

How a call becomes a job, a loop, and a limit.

- [Prompt anatomy](prompt-anatomy.md) — A call is a list of messages with roles, and the role changes how the text is treated.
- [Chains, versions, and prompt caching](chains-versions-and-prompt-caching.md) — A long job can be several calls, and a repeated prefix does not have to be paid for twice.
- [Context windows and context rot](context-windows-and-context-rot.md) — The window is finite, and filling it can make the model worse at using what is there.
- [Choosing what stays in context](choosing-what-stays-in-context.md) — Context is a budget. You decide what is loaded, summarised, or left out.
- [Workflows and agents](workflows-and-agents.md) — A workflow follows steps you wrote. An agent chooses the next step.
- [The agent loop](the-agent-loop.md) — The loop is propose, run a tool, look at the result, and stop. A person can be one of the stops.
- [What a harness is](what-a-harness-is.md) — The harness is everything around the model: the loop, the tools, the limits, and the record.
- [Durable runs](durable-runs.md) — A run that can stop and start again needs a record of what already happened.
- [Multi-agent patterns and their failure modes](multi-agent-patterns-and-their-failure-modes.md) — Splitting work across agents helps when the jobs are separate, and costs you when they are not.
- [Agent memory](agent-memory.md) — Memory is text you chose to show the model later. It can be stale or wrong.
