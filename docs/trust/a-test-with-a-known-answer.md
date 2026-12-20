---
title: "A test with a known answer"
description: "You write the question and the score before you run the system."
---

!!! abstract "You can explain"

    You write the question and the score before you run the system.

## See it

You want the assistant to refuse when the policy text does not contain the answer. Before you run anything, you write ten questions, the passage each one gets, and the grade: "refused" or "quoted the passage." Then you run the system.

If you write the grade after you see a fluent answer, you will be tempted to move the line. The grade was supposed to be the thing that does not move.

Anthropic's note on agent evaluations makes the same demand in a different shape: decide what good looks like for a multi-step run before you treat a transcript as a success.

## Three moves

1. **The item.** The input, and nothing that leaks the grade. A passage you intend the system to use is part of the input. The label is not.
2. **The grader.** A function from output to pass or fail, written down. Exact match, a unit test, or a rubric with examples. A person can be the grader if the rubric is fixed first.
3. **The run.** Run after the grader exists. If you change the grader, say so, and do not compare the new number with the old one as if they were the same test.

!!! warning "Where it breaks"

    A rubric written to accept the output you already liked is not a test. It is a description of that output.

    A grader that calls the same model you are testing, with no frozen rubric, will drift with the model.

!!! example "Your turn"

    You have one output you like and no rubric yet.

!!! question "Check yourself"

    Why is today the wrong day to score that output?

??? success "Answers"

    You would be writing the rubric to fit it. Write the rubric against the task, then score this output and a few you have not stared at.

## Go further

- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Why an evaluation number lies](why-an-evaluation-number-lies.md)
