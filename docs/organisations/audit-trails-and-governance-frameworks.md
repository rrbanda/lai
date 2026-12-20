---
title: "Audit trails and governance frameworks"
description: "NIST, the EU AI Act, ISO 42001, and model-risk rules all ask who is accountable and what was recorded."
---

!!! abstract "You can explain"

    NIST, the EU AI Act, ISO 42001, and model-risk rules all ask who is accountable and what was recorded.

## See it

Four public documents, four different jobs. None of them is a product setting.

NIST's AI Risk Management Framework is a voluntary way to talk about governing, mapping, measuring, and managing AI risk. The EU AI Act is a regulation, with obligations that depend on what the system does and where it is used. ISO/IEC 42001 is a management-system standard for AI. The Federal Reserve's SR 11-7 is guidance on model risk management for banking organisations: validation, controls, and someone accountable for the model.

This page is not legal advice. A lawyer reads the instrument that applies to you. What the four share, at the level of a design, is a named owner and a record of what the system did.

## Three moves

1. **An owner.** A model, a prompt, and a tool have a person who can answer for a change. A committee with no name is not an owner.
2. **A record.** What ran, which version, who called it, and the outcome you are willing to store. The record is the thing an audit asks to see. A policy PDF is not a substitute.
3. **A map from the framework to the record.** For each obligation you actually have, point at the control and the log that satisfies it. A framework you cannot point from is a poster.

!!! warning "Where it breaks"

    Quoting NIST does not mean you are in scope for the EU AI Act, or the reverse. The documents are not interchangeable.

    A log you cannot tie to a version is a story. The auditor will ask which prompt produced the decision.

!!! example "Your turn"

    You have a policy that says "we follow NIST." You have no owner for the credit model and no record of which version scored an application.

!!! question "Check yourself"

    What do you have, and what is the framework asking for that you do not?

??? success "Answers"

    You have a sentence. The framework, and SR 11-7 if you are in its audience, is asking for an owner and a record of the model that made the decision. Write those down. The sentence can stay as the introduction.

## Go further

- [NIST, AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
- [A reference architecture for private models](a-reference-architecture-for-private-models.md)
