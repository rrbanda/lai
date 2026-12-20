---
title: "Metrics, logs, traces, and SLOs"
description: "You need a number, a record of one run, and a line you promised not to cross."
---

!!! abstract "You can explain"

    You need a number, a record of one run, and a line you promised not to cross.

## See it

A dashboard says the service answers in 800 milliseconds at the 95th percentile. That is a metric: one number, over many requests, for a window of time.

A user says their request failed. The metric cannot show you that request. A log line can: time, identity, status, and the error name. A trace can: which model call, which tool, and which of those ate the 800 milliseconds.

A service level objective is the promise. The Site Reliability Engineering book separates the indicator (the number you measure) from the objective (the target). "95th percentile under 1 second over 30 days" is an objective. The 800 milliseconds is an indicator. You have not broken the promise yet.

## Three moves

1. **Metric.** A number you can alert on. Latency, error rate, tokens, cost. It answers "how is the service?"
2. **Log and trace.** A log is a record of one event. A trace is the tree of spans for one request. They answer "what happened to this call?"
3. **Objective.** A target and a window, agreed before the incident. The gap between the target and total failure is the error budget. Spending it is a decision, not a surprise you rename after the fact.

!!! warning "Where it breaks"

    A metric with no log leaves you unable to find the bad request. A log with no metric leaves you unable to see whether the bad request is rare.

    An objective written after the outage is a description of the outage. It is not a promise.

!!! example "Your turn"

    You have the 800 millisecond figure and a user who waited 30 seconds.

!!! question "Check yourself"

    Which of the three do you still not have?

??? success "Answers"

    The trace, or at least the log, of that user's request. The metric already told you the typical call is fine. It did not identify theirs.

## Go further

- [Beyer et al., Service Level Objectives, Site Reliability Engineering](https://sre.google/sre-book/service-level-objectives/)
- [Evaluating an agent](evaluating-an-agent.md)
