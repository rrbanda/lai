---
title: "Rules around algorithmic trading"
description: "Public rules cover testing, records, and who is responsible for an automated order."
---

!!! abstract "You can explain"

    Public rules cover testing, records, and who is responsible for an automated order.

## See it

This page is not legal advice, and it is not a design for an order router. It is the public idea the rules keep repeating: if software can send an order, someone is responsible for the controls around it.

In the United States, Exchange Act Rule 15c3-5, the market access rule, requires a broker-dealer with market access to have risk controls and supervisory procedures before orders are routed to a market. The text is public. In the European Union, the MiFID II framework has its own organisational requirements for algorithmic trading, including testing and records. Which text applies to you is a lawyer's question. The engineering shape is the same. Controls, tests, and a name.

## Three moves

1. **A control before the order.** Price, size, and destination checks that can reject an order without asking the model. The check is code with a test. It is not a prompt.
2. **A record.** What was sent, when, and which version of the system sent it. You will be asked. "The model decided" is not a record.
3. **A person who can stop it.** A named supervisor can halt the system. A halt that waits for the model to agree is not a halt.

!!! warning "Where it breaks"

    A model that drafts an order is already inside this problem if something will send the draft without a control. Put the control on the send, not on the prose.

    Reading a summary of a rule is not compliance with the rule. Read the instrument that binds you, and have counsel do it with you.

!!! example "Your turn"

    A research assistant can draft a ticket. A separate service can submit orders. They currently share a tool list.

!!! question "Check yourself"

    What do you split, and what has to be true of the service that submits?

??? success "Answers"

    Split the tool lists. The assistant does not get the submit tool. The service that submits has the risk checks, the record, and a person who can stop it. Those are the point of the public rules, whatever the local text adds.

## Go further

- [17 CFR 240.15c3-5](https://www.law.cornell.edu/cfr/text/17/240.15c3-5)
- [AI patterns in capital markets](ai-patterns-in-capital-markets.md)
