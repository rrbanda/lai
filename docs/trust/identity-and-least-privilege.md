---
title: "Identity and least privilege"
description: "An agent should hold only the authority the task needs, and that authority should have a name."
---

!!! abstract "You can explain"

    An agent should hold only the authority the task needs, and that authority should have a name.

## See it

A person asks an agent to read one invoice. You hand the agent a key that can read every invoice, send mail, and change payroll. The task needed one read. The key can do the other two on any later lap, including a lap steered by untrusted text.

Least privilege is the old rule, written down in NIST Special Publication 800-53 as AC-6: allow only the access required to do the job. An agent does not get an exception because it is an agent.

## Three moves

1. **A name.** The action runs as a principal you can put in a log: this user, this agent, this task. "The server's root key" is not a name you can reason about.
2. **A scope.** The credential can read this invoice, or this customer's invoices, and nothing else. Time-limit it. A key that lives forever outlives the task.
3. **A different key for a different job.** Reading and paying are different principals, or at least different credentials. Combining them saves you an integration and costs you a boundary.

!!! warning "Where it breaks"

    A shared key for every agent means every prompt is as powerful as the most powerful agent. One bad run is all of them.

    A scope you do not test will turn out to be wider than the name suggests. Ask for one forbidden read and confirm it fails.

!!! example "Your turn"

    The task is to draft a reply. No data leaves the machine.

!!! question "Check yourself"

    What authority does the agent need, and what do you refuse to attach?

??? success "Answers"

    It needs the draft's inputs and a way to show you the draft. It does not need a send-mail credential. Attach that only on the task that sends, as a different action.

## Go further

- [NIST, SP 800-53 Rev. 5, AC-6 Least Privilege](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [Untrusted text and tool use](untrusted-text-and-tool-use.md)
