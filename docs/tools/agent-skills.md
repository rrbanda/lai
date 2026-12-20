---
title: "Agent skills"
description: "A skill is a packet of instructions, loaded when the task needs it."
---

!!! abstract "You can explain"

    A skill is a packet of instructions, loaded when the task needs it.

## See it

Anthropic describes a skill as a folder. At the top is `SKILL.md`, with a name and a description in front matter. That name and description are what the agent sees up front. The rest of the folder, extra notes and scripts, stays unloaded until the task needs them.

They call this progressive disclosure. In their PDF example, the agent starts with the metadata, then reads `SKILL.md`, then reads a forms note, and only then does the task. A script in the folder can do a mechanical step, such as extracting form fields, instead of asking the model to improvise it.

In the same post they say they published skills as an open standard so the folder can move between agent products. The folder is still instructions and code. Installing it is a decision to follow those instructions.

## Three moves

1. **Metadata first.** The description has to be enough to decide whether this skill applies. If it is vague, the skill is loaded too often or not at all.
2. **The body on demand.** The long instructions load when the skill is chosen. They spend context then, not on every call.
3. **Code for the rigid step.** A script with a test is a better tool than a paragraph that hopes the model will do the arithmetic the same way twice.

!!! warning "Where it breaks"

    A skill is a program you did not write, if you installed someone else's folder. Read it before you give it a tool that can act.

    Two skills with overlapping descriptions will both look applicable. The agent will pick one. You may not like which.

!!! example "Your turn"

    You have a skill whose description is "helps with documents."

!!! question "Check yourself"

    Rewrite the description so it would not load for an email about a contract. What must the new description say?

??? success "Answers"

    Name the job: "Fills the named fields of an Acme PDF form. Use only when the user attached that form." An email about a contract does not match. "Helps with documents" matches almost everything.

## Go further

- [Anthropic, Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
- [MCP in an organisation](mcp-in-an-organisation.md)
