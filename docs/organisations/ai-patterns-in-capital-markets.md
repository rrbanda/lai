---
title: "AI patterns in capital markets"
description: "The common patterns are search over filings, monitoring, and a person who still places the order."
---

!!! abstract "You can explain"

    The common patterns are search over filings, monitoring, and a person who still places the order.

## See it

This is not a trading system and not investment advice. It is where a model shows up in work that already has a filing, an alert, and a person.

A filing is a long document on a public system such as EDGAR. Search and retrieval, from the earlier pages, pull the passage. A person checks the passage against the filing before anyone relies on it.

Monitoring is a stream of exceptions: a number outside a band a person set. The model can cluster the exceptions or draft the note. The band was not the model's idea unless you made that choice on purpose.

An order is a separate action. The person who is allowed to place it still places it. A draft is not an order.

## Three moves

1. **Find the passage.** Retrieve from the filing, with the document id and the date. The model quotes. It does not become the filing.
2. **Group the alerts.** Cluster or rank exceptions so a person reads the new ones. Do not let the model decide that an exception is fine because the note sounds calm.
3. **Leave the order with the person.** The tool list for a research task does not include sending an order. That is a different system, with its own rules, on the next page.

!!! warning "Where it breaks"

    A summary of a filing that invents a figure will be repeated as if it were the filing. Check the figure against the document.

    An alert the model closes on its own is an exception you will not see. Closing is a decision. Log it as one, or do not allow it.

!!! example "Your turn"

    The model drafts "revenue rose 40 percent" from a 10-K. You have not opened the 10-K.

!!! question "Check yourself"

    What do you do before the sentence leaves your desk?

??? success "Answers"

    Open the filing at the passage and read the figure. The draft is a pointer. The filing is the source. The sentence does not go out, and it does not become an order, on the draft alone.

## Go further

- [U.S. SEC, EDGAR](https://www.sec.gov/edgar/search/)
- [GPU cost and build versus buy](gpu-cost-and-build-versus-buy.md)
