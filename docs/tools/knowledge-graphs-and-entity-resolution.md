---
title: "Knowledge graphs and entity resolution"
description: "Names collide. A graph is useful only when the same thing has one identity."
---

!!! abstract "You can explain"

    Names collide. A graph is useful only when the same thing has one identity.

## See it

Three strings. "Apple" in a recipe. "Apple" in a 10-K. "Apple Inc." in a contract.

A graph that merges on the string `Apple` will connect a recipe to a filing. Entity resolution is the step that decides those are not the same node. Hogan et al. survey knowledge graphs as graphs of entities and relations where identity is part of the design, not an afterthought.

An edge, "subsidiary of," is only as true as the two endpoints. A wrong merge makes every edge on that node wrong.

## Three moves

1. **A candidate.** The strings that might be the same thing. Similar names are candidates, not matches.
2. **A decision.** Use more than the name: an identifier, a jurisdiction, a date. Record why you merged or refused.
3. **An edge with endpoints.** Add the relation only after the endpoints are stable ids. Store the document that supports the edge.

!!! warning "Where it breaks"

    A merge you cannot undo will poison every query that touches that node. Keep the decision reversible.

    A graph without sources is a pile of edges nobody can audit. "Subsidiary of" with no filing is a rumour in a database.

!!! example "Your turn"

    The company and the fruit share one node, and that node has an edge to Cupertino.

!!! question "Check yourself"

    What broke, and what is the smallest repair?

??? success "Answers"

    The merge. Split the node into two ids, move the Cupertino edge to the company, and leave the fruit with no headquarters. Do not delete the edge and hope. The edge was on the wrong identity.

## Go further

- [Hogan et al., Knowledge Graphs](https://arxiv.org/abs/2003.02320)
- [Provenance and point-in-time knowledge](provenance-and-point-in-time-knowledge.md)
